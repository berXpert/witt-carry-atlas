"""Interleaved wall time of a whole AdamW update including quantization."""
import argparse
from contextlib import nullcontext
from copy import deepcopy
from statistics import median
from time import perf_counter_ns

import torch
from examples import large as lm
from examples.model import reload_model
from examples.runs import update
from examples.starts import digest
from wittstep.native import backend
from wittdyn.precision import integer_training


def run(c,s,reverse=False):
    dense,tok = reload_model(f"dist/large-prefix-{s}.pt")
    compact,tok2 = reload_model(f"dist/start-{s}.pt")
    assert tok==tok2==c.metadata["tokenizer"]
    nets = dict(dense=dense.train(),compact=compact.train(),full=deepcopy(compact),
                eight=deepcopy(compact),four=deepcopy(compact))
    opts = {k:torch.optim.AdamW(m.parameters(),lr=lm.LR,weight_decay=.01) for k,m in nets.items()}
    times = {k:[] for k in nets}
    losses = {k:[] for k in nets}
    widths = {"eight":8,"four":4}
    gen = torch.Generator().manual_seed(s+1000)
    windows = [c.batch(lm.BATCH,gen) for _ in range(lm.CUT+25)][lm.CUT:]
    for j,b in enumerate(windows):
        keys = list(reversed(nets)) if reverse else list(nets)
        first = j%len(keys)
        for k in keys[first:]+keys[:first]:
            m,opt = nets[k],opts[k]
            start = perf_counter_ns()
            scope = integer_training(m,weight_bits=widths[k]) if k in widths else nullcontext()
            with scope:
                loss = update(m,opt,b,j+lm.CUT,"full" if k=="full" else "plain")
            duration = (perf_counter_ns()-start)*1e-6
            losses[k].append(loss)
            if j>=5:
                times[k].append(duration)
    digests = {k:digest(m) for k,m in nets.items()}
    assert digests["compact"]==digests["full"]
    print(s,{k:round(median(v),2) for k,v in times.items()},flush=True)
    label = "reverse" if reverse else "speed"
    lm.write(dict(seed=s,backend=backend(),update_ms=times,losses=losses,digests=digests),
             f"results/precision-{label}-{s}.json")


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=[35,58,81])
    cli.add_argument("--reverse",action="store_true")
    args = cli.parse_args()
    torch.set_num_threads(1)
    c = lm.corpus()
    print(backend())
    for seed in args.seeds:
        run(c,seed,args.reverse)
