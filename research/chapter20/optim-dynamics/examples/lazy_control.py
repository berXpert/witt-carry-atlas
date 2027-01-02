"""Sparse optimizer control. No forward, backward, or language data involved."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

import torch
from torch import nn
from wittdyn.lazy import LazyEmbeddings


def digest(*ts):
    h = sha256()
    for t in ts:
        h.update(t.detach().numpy().tobytes())
    return h.hexdigest()


@torch.no_grad()
def control(seed):
    torch.manual_seed(seed+17000)
    vocab,width,steps,rows = 16384,128,48,96
    model = nn.Embedding(vocab,width)
    models = [model,deepcopy(model),deepcopy(model)]
    opt = torch.optim.AdamW(model.parameters(),lr=.001)
    t = perf_counter()
    replay = LazyEmbeddings(models[1])
    setup = 1000*(perf_counter()-t)
    skip = LazyEmbeddings(models[2])
    active = set()
    records = [dict(ms=[],read_error=[]) for _ in range(3)]
    grad = torch.zeros_like(model.weight)
    for j in range(steps):
        ids = torch.randperm(vocab)[:rows]
        active.update(ids.tolist())
        lr = .001*(1-j/steps)
        opt.param_groups[0]["lr"] = lr
        grad.zero_()
        grad[ids] = torch.randn(rows,width)
        for m in models:
            m.weight.grad = grad
        expected = model.weight[ids]
        for i in (j%3,(j+1)%3,(j+2)%3):
            if i==0:
                t = perf_counter()
                opt.step()
                ms = 1000*(perf_counter()-t)
                err = 0.
            else:
                ledger = (replay,skip)[i-1]
                t = perf_counter()
                if i==2:
                    # Deliberately wrong. No weight decay or momentum between reads.
                    ledger.last[ids] = j
                ledger.prepare(ids)
                before = perf_counter()-t
                err = float((models[i].weight[ids]-expected).abs().max())
                t = perf_counter()
                ledger.step(lr,verify=False)
                ms = 1000*(before+perf_counter()-t)
            records[i]["ms"].append(ms)
            records[i]["read_error"].append(err)
    state = opt.state[model.weight]
    records[0]["digest"] = digest(model.weight,state["exp_avg"],state["exp_avg_sq"])
    pre = replay.work.copy()
    t = perf_counter()
    pair = replay.flush()[""]
    flush = 1000*(perf_counter()-t)
    records[1]["digest"] = digest(models[1].weight,*pair)
    assert records[1]["digest"]==records[0]["digest"]
    assert max(records[1]["read_error"])==0<max(records[2]["read_error"])
    return dict(seed=seed,vocab=vocab,width=width,steps=steps,rows=rows,seen=len(active),
                setup_ms=setup,flush_ms=flush,work=pre,flushed=replay.work,
                dense=records[0],replay=records[1],skip=records[2])


if __name__=="__main__":
    torch.set_num_threads(1)
    out = [control(seed) for seed in (35,58,81)]
    Path("results/lazy-control.json").write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
