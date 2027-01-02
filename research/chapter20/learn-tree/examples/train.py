"""Paired compression of the archived width-96 dense models, then 300 updates."""
import argparse
import json
import math
from pathlib import Path
import time

import torch
from torch.nn import functional as F
from wittrank import Corpus,LanguageModel
from witttree.model import projections

from witthier.model import HierarchyLM,moments


ROOT = Path(__file__).resolve().parents[1]
OLD = ROOT.parent/"rank-lm"
if not OLD.is_dir():
    OLD = ROOT.parents[3]/"witt-vela-rank-lm/research/chapter20/rank-lm"
TREE = ROOT.parent/"rank-tree"
if not TREE.is_dir():
    TREE = ROOT.parents[3]/"witt-vela-rank-tree/research/chapter20/rank-tree"
SEEDS = (35,58,81)
VARIANTS = ("fixed","random","leaves","learned","fixed_active","learned_active","select_active",
            "leaves_active","random_active","fixed_flat_active","learned_flat_active",
            "select_bytes_active","task_active","auto_active","auto_bytes_active")


def schedule(step,steps,peak):
    warmup = min(50,steps//4)
    if step<=warmup:
        return peak*step/warmup
    return peak*(.55+.45*math.cos(math.pi*(step-warmup)/(steps-warmup)))


@torch.no_grad()
def evaluate(m,c,split):
    m.prepare()
    correct = n = 0
    total = 0.
    for x,y,t in c.batches(split):
        logits = m(x,y)
        total += F.cross_entropy(logits.flatten(0,1),t.flatten(),reduction="sum").item()
        correct += (logits.argmax(-1)==t).sum().item()
        n += t.numel()
    return dict(n=n,nll=total/n,ppl=math.exp(total/n),bpc=total/n/math.log(2),acc=correct/n)


def tune(model,corpus,seed):
    opt = torch.optim.AdamW(model.parameters(),lr=.001,weight_decay=.01)
    rng = torch.Generator().manual_seed(8000+seed)
    model.train()
    for step in range(1,301):
        x,y,t = corpus.batch(16,rng)
        opt.param_groups[0]["lr"] = schedule(step,300,.003)/3
        opt.zero_grad(set_to_none=True)
        loss = F.cross_entropy(model(x,y).flatten(0,1),t.flatten())
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(),1.,error_if_nonfinite=True)
        opt.step()


@torch.no_grad()
def errors(m,source,covs):
    num = den = cn = cd = 0.
    for i,name,p in projections(source):
        kernel = getattr(m.layers[i],name)
        w = p.matrix().double()
        e = w-kernel.matrix().double()
        c = covs[f"{i}.{name}"]
        num += float(e.square().sum())
        den += float(w.square().sum())
        cn += float(((e@c)*e).sum())
        cd += float(((w@c)*w).sum())
    return dict(weight=(num/den)**.5,calibration_output=(cn/cd)**.5)


def setup(seed,c):
    dense,alphabet = LanguageModel.load(OLD/"dist"/f"dense-{seed}.pt")
    old,_ = LanguageModel.load(OLD/"dist"/f"jointFixed-{seed}.pt")
    assert c.alphabet==alphabet
    rng = torch.Generator().manual_seed(9000+seed)
    cov = moments(dense,(c.batch(32,rng)[:2] for _ in range(8)))
    return dense,old.config,cov


def run(seed,names,c):
    dense,cfg,cov = setup(seed,c)
    for name in names:
        active = name.endswith("_active")
        start = time.perf_counter()
        method = name.split("_")[0]
        ranks = (0,0,18,0,18) if "_bytes_" in name else cfg.ranks
        m = HierarchyLM.from_dense(dense,cfg.groups,ranks,method=method,
                                   covariances=cov if active else None,seed=seed,
                                   global_factor="_flat_" in name)
        params = sum(p.numel() for p in m.parameters())
        assert params==(87425 if "_bytes_" in name else 89729)
        row = dict(seed=seed,method=name,params=params,groups=cfg.groups,layout=m.layout,
                   fit_seconds=time.perf_counter()-start,sha256=c.sha256,
                   index_bytes=sum(b.numel()*b.element_size() for b in m.buffers()),
                   errors=errors(m,dense,cov),before=evaluate(m,c,"test"))
        print(seed,name,round(row["before"]["ppl"],4),row["errors"],flush=True)
        tune(m,c,seed)
        path = ROOT/"dist"/f"{name}-{seed}.pt"
        m.save(path,c.alphabet)
        loaded,abc = HierarchyLM.load(path)
        assert abc==c.alphabet
        row.update(valid=evaluate(loaded,c,"valid"),test=evaluate(loaded,c,"test"))
        assert row["test"]==evaluate(m,c,"test")
        print(seed,name,"after",round(row["test"]["ppl"],5),flush=True)
        (ROOT/"results"/f"{name}-{seed}.json").write_text(json.dumps(row,indent=2)+"\n")


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=SEEDS)
    cli.add_argument("--names",nargs="+",default=VARIANTS)
    args = cli.parse_args()
    torch.set_num_threads(1)
    corpus = Corpus(ROOT/"dist/shakespeare.txt")
    for s in args.seeds:
        run(s,args.names,corpus)
