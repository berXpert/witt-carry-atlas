"""Identical input windows, optimizer and rank budgets for direct compact training."""
import argparse
from dataclasses import asdict
from hashlib import sha256
import json
import math
from pathlib import Path
import time

import torch
from torch.nn import functional as F
from wittrank import Config, Corpus
from witttree.model import projections
from witthier.model import HierarchyLM

from wittprobe.rewire import Rewire,compact_lm


ROOT = Path(__file__).resolve().parents[1]
RANK = ROOT.parent/"rank-tree"
if not RANK.is_dir():
    RANK = ROOT.parents[3]/"witt-vela-rank-tree/research/chapter20/rank-tree"
GROUPS = (8,4,4,8,2)
RANKS = (0,0,18,0,18)
SEEDS = (35,58,81)
VARIANTS = ("guided","static","random","replay","shuffle","ungated",
            "shuffle_guided","shuffle_random","shuffle_random_replay","shuffle_blind",
            "random_replay","interleave","interleave_random","interleave_guided",
            "interleave_random_replay","interleave_blind")
EVENTS = set(range(10,211,10))|set(range(225,601,25))|set(range(650,901,50))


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


def build(seed,family,name):
    torch.manual_seed(seed)
    cfg = Config(groups=GROUPS,rank=RANKS,rotation=1)
    layouts = ({},{},{2:12,4:6},{},{2:18}) if family=="tree" else ({},{},{1:18},{},{1:18})
    start = name.split("_")[0]
    if start not in ("interleave","shuffle"):
        start = "identity"
    return compact_lm(cfg,layouts,start=start,seed=seed+4000)


def tag(family,name,seed):
    return f"rewire-{family}-{name}-{seed}"


@torch.no_grad()
def init_order(m,name,seed,family):
    if name=="replay" or name.endswith("_replay"):
        source = "guided" if name=="replay" else name.removesuffix("_replay")
        # Recreate only the chosen permutations, using the recorded swaps.
        data = json.loads((ROOT/"results"/(tag(family,source,seed)+".json")).read_text())
        from wittprobe.rewire import Swap
        Rewire(m).apply(Swap(**s) for e in data["events"] for s in e["swaps"])


def moved(m):
    return sum(int((v.long()//(len(v)//p.g)!=torch.arange(len(v))//(len(v)//p.g)).sum())
               for _,_,p in projections(m) for v in (p.take,p.restore))


def write_record(path,record):
    # Keep the JSON machine-readable and review each event on its own line.
    text = json.dumps(dict(record,events=[]),indent=2)
    if record["events"]:
        lines = ",\n".join("    "+json.dumps(e) for e in record["events"])
        text = text.replace('"events": []','"events": [\n'+lines+"\n  ]")
    path.write_text(text+"\n")


def run(c,seed,family,name):
    m = build(seed,family,name)
    init_order(m,name,seed,family)
    ctrl = Rewire(m)
    policy = name.removeprefix("interleave_").removeprefix("shuffle_")
    opt = torch.optim.AdamW(m.parameters(),lr=.003,weight_decay=.01)
    rng = torch.Generator().manual_seed(seed+1000)
    control = torch.Generator().manual_seed(seed+2000) if policy=="random" else None
    if policy=="blind":
        control = torch.Generator().manual_seed(seed+6000)
        ref = json.loads((ROOT/"results"/(tag(family,name.removesuffix("blind")+"random",seed)+".json")).read_text())
        accepted = {e["step"]:len(e["swaps"]) for e in ref["events"]}
    params = sum(p.numel() for p in m.parameters())
    extra = sum(b.numel()*b.element_size() for b in m.buffers())
    assert params==87425 and extra==9216
    events,trace = [],[]
    digest = sha256()
    start = time.perf_counter()
    for step in range(1,1201):
        x,y,t = c.batch(16,rng)
        digest.update(torch.cat((x,t),dim=1).byte().numpy().tobytes())
        opt.param_groups[0]["lr"] = schedule(step,1200,.003)
        opt.zero_grad(set_to_none=True)
        def loss():
            return F.cross_entropy(m(x,y).flatten(0,1),t.flatten())
        if policy in ("guided","random","ungated","blind") and step in EVENTS:
            if policy=="blind":
                chosen = ctrl.propose(random_generator=control)[:accepted[step]]
                info = dict(forwards=0)
                ctrl.apply(chosen)
            elif policy=="ungated":
                chosen,info = ctrl.propose()[:3],dict(forwards=0)
                ctrl.apply(chosen)
            else:
                chosen,info = ctrl.choose(loss,random_generator=control)
            events.append(dict(step=step,swaps=[asdict(s) for s in chosen],**info))
        if policy in ("guided","random","ungated","blind") and any(step+k in EVENTS for k in (1,2,3)):
            with ctrl.observe():
                z = loss()
                z.backward()
        else:
            z = loss()
            z.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
        opt.step()
        if step%100==0:
            trace.append(float(z.detach()))
    elapsed = time.perf_counter()-start
    ref = json.loads((RANK/"results/baselines.json").read_text())
    assert digest.hexdigest()==ref["sampling"]["main"]["windows_sha256"][str(seed)]
    assert ref["corpus"]["sha256"]==c.sha256
    key = tag(family,name,seed)
    path = ROOT/"dist"/(key+".pt")
    m.save(path,c.alphabet)
    restored,alphabet = HierarchyLM.load(path)
    assert c.alphabet==alphabet
    with torch.no_grad():
        torch.testing.assert_close(m.prepare()(x,y),restored(x,y),atol=0,rtol=0)
    record = dict(seed=seed,name=name,family=family,layout=m.layout,groups=GROUPS,
                  params=params,index_bytes=extra,sha256=c.sha256,windows=digest.hexdigest(),
                  steps=1200,batch=16,targets=614400,events=events,trace=trace,elapsed=elapsed,
                  moved=moved(m),swaps=sum(len(e["swaps"]) for e in events),
                  additional_forwards=sum(e["forwards"] for e in events),
                  valid=evaluate(restored,c,"valid"),test=evaluate(restored,c,"test"))
    write_record(ROOT/"results"/(key+".json"),record)
    print(key,record["swaps"],record["moved"],round(elapsed,2),
          round(record["valid"]["ppl"],5),round(record["test"]["ppl"],5),flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",default=SEEDS,type=int)
    cli.add_argument("--names",nargs="+",default=VARIANTS,choices=VARIANTS)
    cli.add_argument("--family",default="tree",choices=("tree","flat"))
    args = cli.parse_args()
    torch.set_num_threads(1)
    c = Corpus(ROOT/"dist/shakespeare.txt")
    for s in args.seeds:
        for variant in args.names:
            run(c,s,args.family,variant)
