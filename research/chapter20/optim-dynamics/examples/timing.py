"""Rotating matched CPU training benchmark, no evaluation or data loading in timers."""
from copy import deepcopy
from hashlib import sha256
from statistics import median
from time import perf_counter

import torch
from torch.nn import functional as F
from examples import large as lm
from examples.train import load,schedule
from examples.starts import digest
from examples.frames import apply
from wittdyn.frame import discover_frame
from wittdyn.stream import StreamAdamW
from wittdyn.partition import partition_adamw,fused_probe
import argparse


MODES = ("dense","block","suffix","foreach","fused","stream","rms16","frame","dense_stream")


FOLLOWUP = ("dense","dense_partition","suffix","partition","stream","fused")


def bench(c,s,followup):
    modes = FOLLOWUP if followup else MODES
    compact = load(c,s,"compact")[0]
    dense = load(c,s,"dense")[0]
    nets = {}
    for k in modes:
        m = deepcopy(dense if k.startswith("dense") else compact).train()
        if k in ("partition","dense_partition"):
            opt = partition_adamw(m.parameters())
        elif k in ("stream","rms16","frame","dense_stream"):
            opt = StreamAdamW(m.parameters(),storage="rms16" if k=="rms16" else "fp32")
        else:
            options = {k:True} if k in ("foreach","fused") else {}
            opt = torch.optim.AdamW(m.parameters(),weight_decay=.01,**options)
        nets[k] = m,opt
    times = {k:dict(total=[],optimizer=[]) for k in modes}
    gen = torch.Generator().manual_seed(s+1000)
    h = sha256()
    frame = None
    for j in range(120+2+18):
        x,y = c.batch(4,gen)
        if j<120:
            continue
        for arr in (x,y):
            h.update(arr.numpy().tobytes())
        if j==122 and not followup:
            start = perf_counter()
            frame = discover_frame(*nets["frame"])
            discovery = perf_counter()-start
        shift = (j-122)%len(modes)
        for k in modes[shift:]+modes[:shift]:
            m,opt = nets[k]
            start = perf_counter()
            opt.zero_grad(set_to_none=True)
            for group in opt.param_groups:
                group["lr"] = schedule(j,360)
            if k=="frame" and frame is not None:
                z = frame.call(m,x,forward=apply)
            elif k in ("dense","block","dense_partition"):
                z = m(x)[:,-64:]
            else:
                z = apply(m,x)
            loss = F.cross_entropy(z.flatten(0,1),y.flatten())
            loss.backward()
            torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
            t = perf_counter()
            opt.step()
            end = perf_counter()
            if j>=122:
                times[k]["total"].append(1000*(end-start))
                times[k]["optimizer"].append(1000*(end-t))
    hashes = {k:digest(m) for k,(m,_) in nets.items()}
    record = dict(seed=s,windows=h.hexdigest(),times=times,digests=hashes)
    if followup:
        record["accepted_sizes"] = fused_probe()
        lm.write(record,f"results/dispatch-{s}.json")
    else:
        record["discovery_s"] = discovery
        lm.write(record,f"results/timing-{s}.json")
    for k in modes:
        print(s,k,round(median(times[k]["total"]),3),round(median(times[k]["optimizer"]),3),
              hashes[k]==hashes["dense" if k.startswith("dense") else "suffix" if followup else "block"],flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--followup",action="store_true")
    args = cli.parse_args()
    torch.set_num_threads(1)
    data = lm.corpus()
    for s in (35,58,81):
        bench(data,s,args.followup)
