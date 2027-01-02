"""Check complete optimizer trajectories and count the matrix work omitted."""
import argparse
from copy import deepcopy
from hashlib import sha256
import json
import math
from pathlib import Path
from time import perf_counter

import torch
from torch.nn import functional as F

from examples import large as lm
from examples.model import reload_model
from examples.starts import digest
from wittstep.suffix import suffix_logits


def run(c,seed,kind):
    dense = kind=="dense"
    file = f"dist/large-prefix-{seed}.pt" if dense else f"dist/start-{seed}.pt"
    m,tok = reload_model(file)
    assert tok==c.metadata["tokenizer"]
    m.train()
    other = deepcopy(m)
    ref = torch.optim.AdamW(m.parameters(),lr=lm.LR,weight_decay=.01)
    opt = torch.optim.AdamW(other.parameters(),lr=lm.LR,weight_decay=.01)
    gen = torch.Generator().manual_seed(seed+1000)
    windows = sha256()
    times = {"original":[],"suffix":[]}
    same = dict(logits=0,loss=0,gradient=0,clipped=0,weight=0,first=0,second=0,age=0)
    before = perf_counter()
    for j in range(lm.TOTAL):
        x,y = c.batch(lm.BATCH,gen)
        if j<lm.CUT:
            continue
        for t in (x,y):
            windows.update(t.numpy().tobytes())
        values = []
        rate = lm.LR*min((j+1)/30,1)*(.55+.45*math.cos(math.pi*j/lm.TOTAL))
        def grad(key,net,optimizer):
            t = perf_counter()
            optimizer.param_groups[0]["lr"] = rate
            optimizer.zero_grad(set_to_none=True)
            z = net(x)[:,-lm.SPAN:] if key=="original" else suffix_logits(net,x,lm.SPAN)
            loss = F.cross_entropy(z.flatten(0,1),y.flatten())
            loss.backward()
            times[key].append(perf_counter()-t)
            return z.detach(),loss.detach()
        order = [("original",m,ref),("suffix",other,opt)]
        if j%2:
            order.reverse()
        for args in order:
            values.append(grad(*args))
        for i,k in enumerate(("logits","loss")):
            same[k] += int(torch.equal(values[0][i],values[1][i]))
        pairs = list(zip(m.parameters(),other.parameters(),strict=True))
        same["gradient"] += int(all(torch.equal(p.grad,q.grad) for p,q in pairs))
        for key,net,optimizer in order:
            t = perf_counter()
            torch.nn.utils.clip_grad_norm_(net.parameters(),1.,error_if_nonfinite=True)
            optimizer.step()
            times[key][-1] += perf_counter()-t
        same["clipped"] += int(all(torch.equal(p.grad,q.grad) for p,q in pairs))
        same["weight"] += int(all(torch.equal(p,q) for p,q in pairs))
        for k,attr in (("age","step"),("first","exp_avg"),("second","exp_avg_sq")):
            same[k] += int(all(torch.equal(ref.state[p][attr],opt.state[q][attr]) for p,q in pairs))
        if (j+1)%40==0:
            print(kind,j+1,same,round(perf_counter()-before,2),flush=True)
    meta = json.loads(Path("results/previous.json").read_text())["rows"][str(seed)]
    assert windows.hexdigest()==meta["windows"]
    final = lm.evaluate(other.eval(),c)
    assert lm.evaluate(m.eval(),c)==meta["dense" if dense else "block"]
    lm.write(dict(seed=seed,kind=kind,windows=windows.hexdigest(),same=same,
                  original=digest(m),suffix=digest(other),seconds=times,final=final),
             f"results/paired-{kind}-{seed}.json")


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seed",type=int,default=35)
    cli.add_argument("--kind",choices=["dense","compact"],default="compact")
    args = cli.parse_args()
    torch.set_num_threads(1)
    run(lm.corpus(),args.seed,args.kind)
