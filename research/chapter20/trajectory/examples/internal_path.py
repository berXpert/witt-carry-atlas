"""Discover execution scales in a Qwen restricted-vocabulary adapter."""
import argparse
import json
import math
from pathlib import Path

import torch
from examples.internal_restricted import objective,prepare
from examples.internal_report import SEEDS,read
from wittpath.internal import InternalAdapter
from wittpath.frames import frame_model,discover,install_,scales,simulate


def step(m,opt,project,batch):
    opt.zero_grad(set_to_none=True)
    objective(m,project,batch).backward()
    torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
    opt.step()


def run(seed,project,data,baseline):
    torch.manual_seed(seed)
    m = frame_model(InternalAdapter(9728,2560,4,gain=3.75))
    opt = torch.optim.AdamW(m.parameters(),lr=.0005)
    stream,aux,probe = [torch.Generator().manual_seed(seed+s) for s in (1000,6000,7000)]
    def draw(gen):
        ids = torch.randint(len(data["train"][0]),(64,),generator=gen)
        return tuple(t[ids] for t in data["train"])
    events = []
    trace = []
    for i in range(1,81):
        if i==17:
            opt = torch.optim.AdamW(m.parameters(),lr=.0005)
        step(m,opt,project,draw(stream))
        if i in (16,32,48,64):
            batches = [draw(aux) for _ in range(4)]
            x,h = draw(probe)[:2]
            def advance(trial,optimizer,j):
                step(trial,optimizer,project,batches[j-1])
            # Step 16 is followed by a scheduled fresh optimizer on every arm.
            future = torch.optim.AdamW(m.parameters(),lr=.0005) if i==16 else opt
            choices = [discover(m,lambda obj:obj(x,h),optimizer=future,advance=advance,horizons=u)
                       for u in ((0,),(0,1,4))]
            before = scales(m)
            install_(m,choices[1].values)
            values = [q.values["active"].tolist() for q in choices]
            events.append(dict(step=i,previous=before["active"].tolist(),current=values[0],path=values[1]))
        if i%8==0:
            with torch.no_grad():
                trace.append([i,float(objective(m,project,data["valid"]))])
    assert trace==baseline["trace"]
    measured = {}
    for name,value in [("base",None),("uniform",[1.]*4),("current",events[-1]["current"]),
                       ("path",events[-1]["path"])]:
        with simulate(m,bits=None if value is None else 4,values=None if value is None else {"active":value}):
            measured[name] = math.exp(float(objective(m,project,data["test"])))
    assert measured["base"]==baseline["last_ppl"]
    print(seed,events[-1],measured,flush=True)
    return dict(seed=seed,events=events,trace=trace,scores=measured)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("cache",type=Path)
    args = cli.parse_args()
    torch.set_num_threads(1)
    project,data = prepare(torch.load(args.cache,weights_only=True,mmap=True))
    reference = {r["seed"]:r for r in read("restricted")["runs"] if r["rank"]==4}
    rows = [run(s,project,data,reference[s]) for s in SEEDS]
    Path("results/internal-path.json").write_text(json.dumps(rows,indent=2)+"\n")
