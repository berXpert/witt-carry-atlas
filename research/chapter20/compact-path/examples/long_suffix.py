"""Separate eight-step suffix reduction check at the trained WikiText-2 checkpoints."""
import argparse
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path

import torch
from torch.nn import functional as F
from examples import large as lm
from examples.long_text import LongCorpus,SPAN
from examples.long_prefix import draw,optimizer,BATCH
from examples.model import reload_model
from wittstep.suffix import suffix_logits


def tail_weight_count(m):
    final = m.transformer.h[-1]
    names = (final.attn.c_proj,final.mlp.c_fc,final.mlp.c_proj,m.lm_head)
    return sum(p.numel() for layer in names for p in layer.parameters() if p.ndim==2)


def logits(m,x,mode):
    if mode=="reference":
        return m(x)[:,-SPAN:]
    return suffix_logits(m,x,SPAN,stable={"full":True,"bias":"bias","naive":False}[mode])


@torch.no_grad()
def discrepancy(a,b):
    gaps = [float((x-y).abs().max()) for x,y in zip(a,b,strict=True)]
    return max(gaps)


def run(c,s,kind):
    path = Path(f"dist/long-{kind}-{s}.pt")
    record = json.loads(Path(f"results/long-run-{s}.json").read_text())
    assert record["runs"][kind]["checkpoint"]==sha256(path.read_bytes()).hexdigest()
    base,tok = reload_model(path)
    assert tok==c.metadata["tokenizer"]
    modes = ("reference","full","bias","naive") if kind=="floor" else ("reference","full","naive")
    models = {name:deepcopy(base) for name in modes}
    opts = {name:optimizer(m) for name,m in models.items()}
    for o in opts.values():
        o.param_groups[0]["lr"] = .00015
    gen = torch.Generator().manual_seed(s+20000)
    h = sha256()
    trace = []
    for j in range(8):
        x,t = draw(c,gen,h)
        errors = {}
        for k,m in models.items():
            o = opts[k]
            o.zero_grad(set_to_none=True)
            z = logits(m,x,k)
            v = F.cross_entropy(z.flatten(0,1),t.flatten())
            v.backward()
            torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
            o.step()
            if k=="reference":
                ref,loss = z.detach(),float(v.detach())
                continue
            def params(name):
                return list(models[name].parameters())
            def gradients(name):
                return [p.grad for p in params(name) if p.grad is not None]
            def moments(name):
                return [opts[name].state[p][key] for p in params(name) if p.grad is not None
                        for key in ("exp_avg","exp_avg_sq","step")]
            errors[k] = dict(logits=discrepancy([ref],[z]),loss=abs(loss-float(v.detach())),
                             gradients=discrepancy(gradients("reference"),gradients(k)),
                             parameters=discrepancy(params("reference"),params(k)),
                             moments=discrepancy(moments("reference"),moments(k)))
        trace.append(errors)
    q,_ = c.batch(BATCH,gen)
    with torch.no_grad():
        reference = models["reference"](q)[:,-SPAN:]
        probe = {k:float((reference-m(q)[:,-SPAN:]).norm()/reference.norm())
                 for k,m in models.items() if k!="reference"}
    weights = tail_weight_count(base)
    out = dict(seed=s,kind=kind,checkpoint=record["runs"][kind]["checkpoint"],windows=h.hexdigest(),
               trace=trace,probe=probe,tail=weights,saved_forward=weights*BATCH*(SPAN-1))
    lm.write(out,f"results/long-suffix-{kind}-{s}.json")
    print(s,kind,probe,out["saved_forward"],flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=[35,58,81])
    torch.set_num_threads(1)
    windows = LongCorpus()
    for seed in cli.parse_args().seeds:
        for name in ("dense","floor"):
            run(windows,seed,name)
