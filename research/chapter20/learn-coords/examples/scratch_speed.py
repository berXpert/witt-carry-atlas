"""Interleaved matched training and inference costs, separate from long run clocks."""
import argparse
import json
from pathlib import Path
from statistics import median
from time import perf_counter

import torch
from torch.nn import functional as F
from wittrank import Corpus
from examples.model import inputs,logits,reload_model,REVISION


def measure(seed,previous,extended=False):
    c = Corpus()
    paths = {mode:Path(f"dist/scratch-{mode}-{seed}.pt") for mode in ("dense","half","quarter","narrow136","narrow96")}
    if previous:
        for mode in ("balanced","balancedquarter"):
            paths[mode] = previous/f"scale-{mode}-{seed}.pt"
    if extended:
        for mode,stem in (("learned-half","coords-auto-300-50"),("learned-quarter","coords-auto-900-25")):
            paths[mode] = Path(f"dist/{stem}-{seed}.pt")
    models = {}
    for mode,path in paths.items():
        m,abc = reload_model(path)
        assert abc==c.alphabet
        models[mode] = m
    optimizers = {k:torch.optim.AdamW(m.parameters(),lr=.001,weight_decay=.01) for k,m in models.items()}
    generator = torch.Generator().manual_seed(9000+seed)
    def batch():
        x,y,t = c.batch(16,generator)
        return inputs(x,y),t

    def step(mode,z,t):
        m = models[mode]
        opt = optimizers[mode]
        opt.zero_grad(set_to_none=True)
        scores = logits(m,z)
        loss = F.cross_entropy(scores.flatten(0,1),t.flatten())
        loss.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.)
        opt.step()
        return loss.detach()

    @torch.no_grad()
    def infer(mode,z,t):
        return models[mode](z)

    # Stop gradients for all inference. Training trials modify only the
    # in-memory copies and are discarded after the measurement.
    names = list(models)
    ms = {}
    for kind,fn in (("forward",infer),("step",step)):
        for m in models.values():
            m.train(kind=="step")
        samples = ms[kind] = {mode:[] for mode in names}
        for j in range(2+4*len(names)):
            z,t = batch()
            offset = j%len(names)
            for mode in names[offset:]+names[:offset]:
                start = perf_counter()
                out = fn(mode,z,t)
                elapsed = perf_counter()-start
                assert torch.isfinite(out).all()
                if j>=2:
                    samples[mode].append(1000*elapsed)
                del out
        print(seed,kind,{name:round(median(v),4) for name,v in samples.items()},flush=True)
    return dict(seed=seed,revision=REVISION,corpus=c.sha256,ms=ms)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--previous",type=Path,help="wittplan dist directory containing prior checkpoint controls")
    cli.add_argument("--extended",action="store_true",help="include learned coordinates and write a separate run")
    args = cli.parse_args()
    torch.set_num_threads(1)
    rows = [measure(seed,args.previous,args.extended) for seed in (35,58,81)]
    path = Path("results/extended.json" if args.extended else "results/scratch-speed.json")
    path.write_text(json.dumps(rows,indent=2)+"\n")
