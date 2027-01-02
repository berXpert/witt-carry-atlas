"""Paired training and evaluation with the prior language benchmark."""
import argparse
import json
import math
from pathlib import Path
import time

import torch
from torch.nn import functional as F
from wittrank import Config,Corpus

from witttree.model import TreeLM
from witttree.projection import levels


GROUPS = {35:(8,8,4,4,2),58:(8,4,4,8,2),81:(8,4,4,8,2)}


def distribute(budget,keys):
    k = len(keys)
    return {h:budget//k+int(j<budget%k) for j,h in enumerate(keys) if budget//k+int(j<budget%k)}


def layout(name,groups):
    result = []
    for i,g in enumerate(groups):
        active = i in (2,4)
        budget = 20 if active else 0
        if name=="even":
            result.append(distribute(8,levels(g)))
        elif name=="flat":
            result.append(distribute(budget,[1]))
        elif name=="root":
            result.append(distribute(budget,[2]))
        elif name=="near":
            result.append(distribute(budget,[g]))
        elif name=="tree":
            result.append(distribute(budget,levels(g)))
        elif name=="hybrid":
            result.append(distribute(budget,(1,)+levels(g)))
        elif name in ("online","online_flat","online_mix"):
            result.append(distribute(8,((1,) if name=="online_flat" else
                                    ((1,)+levels(g) if name=="online_mix" else levels(g)))))
        else:
            raise ValueError(name)
    return tuple(result)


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


def run(name,seed,c,wide=False):
    d,steps,batch,peak = (768,256,8,.001) if wide else (96,1200,16,.003)
    uniform = name.startswith("uniform_")
    groups = (4,)*5 if uniform else GROUPS[seed]
    variant = name.removeprefix("uniform_")
    if name.startswith("replay"):
        origin = name.replace("replay","online",1)
        history = json.loads(Path(f"results/96-{origin}-{seed}.json").read_text())
        if tuple(history["groups"])!=groups:
            raise ValueError("incompatible allocation")
        rows = history["layout"]
    else:
        rows = layout(variant,groups)
    spec = tuple({int(h):r*(d//96) for h,r in a.items()} for a in rows)
    torch.manual_seed(seed)
    m = TreeLM(Config(width=d,groups=groups),spec)
    optim = torch.optim.AdamW(m.parameters(),lr=peak,weight_decay=.01)
    rng = torch.Generator().manual_seed(1000+seed)
    params = sum(p.numel() for p in m.parameters())
    events = []
    if variant.startswith("online"):
        from witttree.allocate import RankController
        controller = RankController(m,levels_mode=variant)
    changes = {round(steps*j/12) for j in range(1,9)} if variant.startswith("online") else set()
    start = time.perf_counter()
    for step in range(1,steps+1):
        x,y,t = c.batch(batch,rng)
        optim.param_groups[0]["lr"] = schedule(step,steps,peak)
        optim.zero_grad(set_to_none=True)
        if step in changes:
            controller.capture()
        logits = m(x,y)
        loss = F.cross_entropy(logits.flatten(0,1),t.flatten())
        loss.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
        optim.step()
        if step in changes:
            events.append(controller.rebalance(optim,step))
            assert sum(p.numel() for p in m.parameters())==params
    elapsed = time.perf_counter()-start
    valid = evaluate(m,c,"valid")
    test = evaluate(m,c,"test")
    tag = f"{d}-{name}-{seed}"
    result = dict(name=name,seed=seed,width=d,groups=groups,steps=steps,batch=batch,
                  params=params,initial=spec,layout=m.layout,events=events,
                  elapsed=elapsed,valid=valid,test=test)
    m.save(Path("dist")/(tag+".pt"),c.alphabet)
    Path("results",tag+".json").write_text(json.dumps(result,indent=2)+"\n")
    print(tag,params,round(elapsed,2),round(valid["ppl"],5),round(test["ppl"],5),m.layout,flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=list(GROUPS))
    cli.add_argument("--names",nargs="+")
    cli.add_argument("--wide",action="store_true")
    args = cli.parse_args()
    torch.set_num_threads(1)
    if args.names is None:
        args.names = ["tree","replay"] if args.wide else [
            "tree","root","near","even","hybrid","online","online_flat","online_mix",
            "replay","replay_flat","replay_mix","uniform_even","uniform_tree",
            "uniform_online","uniform_online_flat"]
    corpus = Corpus()
    for s in args.seeds:
        for variant in args.names:
            run(variant,s,corpus,args.wide)
