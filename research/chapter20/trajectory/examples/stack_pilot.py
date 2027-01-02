"""Discover a factor scale by matching held-out training predictions to dense."""
from hashlib import sha256
import json
import math
from pathlib import Path
from time import perf_counter

import torch
from torch.nn import functional as F
from examples.stack_run import CACHE,SEEDS,STEPS,BATCH,COUNTS,SCALES,setup
from wittpath.stack import discover_stack_scale


def pilot(cache,seed,lr):
    g = torch.Generator().manual_seed(seed)
    schedule = torch.randperm(COUNTS["train"],generator=g)
    rows = schedule[STEPS*BATCH:STEPS*BATCH+32].reshape(8,4)
    probe = schedule[STEPS*BATCH+32:STEPS*BATCH+40]
    bank = cache["train"]
    support = [(bank["x"][r],bank["target"][r]) for r in rows]
    x = bank["x"][probe]

    def optimizer(model):
        params = [p for p in model.parameters() if p.requires_grad]
        opt = torch.optim.AdamW(params,lr=lr,weight_decay=.01)
        j = 0
        def step(batch):
            nonlocal j
            opt.param_groups[0]["lr"] = lr*min(1,(j+1)/5)*(.55+.45*math.cos(math.pi*j/STEPS))
            inputs,target = batch
            opt.zero_grad(set_to_none=True)
            loss = F.cross_entropy(model(inputs).flatten(0,1),target.flatten())
            loss.backward()
            torch.nn.utils.clip_grad_norm_(params,1.,error_if_nonfinite=True)
            opt.step()
            j += 1
        return step

    start = perf_counter()
    dense,_ = setup(cache,"dense")
    split,_ = setup(cache,"split")
    scale,tables = discover_stack_scale(dense,split,support,optimizer,lambda m:m(x))
    mode, = [m for m,v in SCALES.items() if v==scale]
    rec = dict(seed=seed,lr=lr,seconds=perf_counter()-start,table=tables,mode=mode,
               scale=scale,support=rows.tolist(),probe=probe.tolist(),
               train=schedule[:STEPS*BATCH].tolist(),
               windows=sha256(schedule[:STEPS*BATCH].numpy().tobytes()).hexdigest())
    print(seed,lr,mode,rec["seconds"],[sum(row["kl"]) for row in tables])
    file = Path(f"results/stack-pilot-{round(lr*10000)}-{seed}.json")
    file.write_text(json.dumps(rec,indent=2)+"\n")


if __name__=="__main__":
    torch.set_num_threads(1)
    data = torch.load(CACHE,map_location="cpu",weights_only=True)
    for value in (.0003,.0001):
        for s in SEEDS:
            pilot(data,s,value)
