"""Tiny readout adapters on frozen local Qwen 4B features, no base-weight updates."""
import argparse
from copy import deepcopy
from hashlib import sha256
import json
import math
from pathlib import Path
from time import perf_counter

import torch
from torch import nn
from torch.nn import functional as F
from wittalgebra.observe import IOProjection
from wittlearn import discover_coordinates
from wittmove.pairs import PairwiseBasis
from wittmove.transport import EvolvingBasis
from wittmove.subset import subset_nll


def score(m,batch):
    x,z,y,c = batch
    return subset_nll(m(x),(z,y,c)).double().mean()


def draw(rows,gen):
    i = torch.randint(len(rows[0]),(64,),generator=gen)
    return tuple(t.index_select(0,i) for t in rows)


def batches(rows,seed,n):
    g = torch.Generator().manual_seed(seed)
    return [draw(rows,g) for _ in range(n)]


@torch.no_grad()
def evaluate(m,rows):
    return float(score(m,rows))


def trial(label,rows,seed,mode):
    torch.manual_seed(seed)
    n,k = 2560,256
    if mode=="dense":
        m = nn.Linear(n,k)
        nn.init.zeros_(m.weight)
        nn.init.zeros_(m.bias)
    else:
        m = IOProjection(torch.randn(16,n)/math.sqrt(n),torch.zeros(k,16),torch.zeros(k))
    train = batches(rows["train"],seed+1000,80)
    start = perf_counter()
    opt = torch.optim.AdamW(m.parameters(),lr=.0005)
    before = []
    events = []
    probe = rows["train"][0][:16]
    control = None
    for i,batch in enumerate(train):
        if i==16:
            if mode in ("axes","drift","pairs","ema"):
                m,_ = discover_coordinates(m.eval(),score,batches(rows["train"],seed+12000,12),methods=("axes",))
            opt = torch.optim.AdamW(m.parameters(),lr=.0005)
            if mode=="drift":
                control = EvolvingBasis(m,opt,interval=16)
            elif mode=="pairs":
                control = PairwiseBasis(m,opt,interval=4)
            elif mode=="ema":
                control = PairwiseBasis(m,opt,interval=4,angle=0.,scale=1.04)
        m.train()
        opt.zero_grad(set_to_none=True)
        loss = score(m,batch)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.)
        if control:
            control.observe()
        opt.step()
        if control:
            with torch.no_grad():
                ref = m(probe)
                event = control.update()
                if event:
                    err = float((ref-m(probe)).abs().max())
                    assert err<1e-4
                    events.append(dict(step=i+1,changed=len(event["changed"]),max_abs=err))
        if (i+1)%8==0:
            before.append((i+1,evaluate(m,rows["valid"]),deepcopy(m.state_dict())))
    elapsed = perf_counter()-start
    step,v,weights = min(before,key=lambda t:t[1])
    end = evaluate(m,rows["test"])
    m.load_state_dict(weights)
    result = evaluate(m,rows["test"])
    print(label,seed,mode,step,v,result,end,flush=True)
    return dict(seed=seed,mode=mode,params=sum(p.numel() for p in m.parameters()),
                train_s=elapsed,validation=[[i,value] for i,value,_ in before],
                step=step,valid=v,test=result,last=end,events=events)


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--replication",action="store_true")
    repeat = cli.parse_args().replication
    seeds = (104,127,150,173,196,219) if repeat else (35,58,81)
    for source in ("instruct","thinking"):
        label = ("repeat-" if repeat else "")+source
        path = Path(f"dist/qwen-{label}.pt")
        cache = torch.load(path,weights_only=True)
        rows = {}
        for split,(x,z,y,c,nll) in cache["splits"].items():
            torch.testing.assert_close(subset_nll(torch.zeros_like(z[:,:-1]),(z,y,c)),nll)
            rows[split] = F.rms_norm(x,(x.size(1),)),z,y,c
        runs = [trial(label,rows,s,mode) for s in seeds
                for mode in ("dense","fixed","axes","drift","pairs","ema")]
        result = dict(cache=sha256(path.read_bytes()).hexdigest(),runs=runs)
        Path(f"results/qwen-{label}.json").write_text(json.dumps(result,indent=2)+"\n")


if __name__=="__main__":
    torch.set_num_threads(1)
    main()
