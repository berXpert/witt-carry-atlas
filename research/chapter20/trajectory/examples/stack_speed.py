"""Interleaved CPU timing of matched suffix training, without prefit or evaluation."""
import json
import math
from pathlib import Path
from statistics import median,mean
from time import perf_counter

import torch
from torch.nn import functional as F
from examples.stack_run import setup,CACHE,STEPS,BATCH,COUNTS,PairwiseBasis

MODES = ("dense","last","split","quarter","pairs")


def main():
    torch.set_num_threads(1)
    cache = torch.load(CACHE,map_location="cpu",weights_only=True)
    bank = cache["train"]
    seed,lr = 35,.0003
    order = torch.randperm(COUNTS["train"],generator=torch.Generator().manual_seed(seed))
    batches = [(bank["x"][r],bank["target"][r]) for r in order[:25*BATCH].split(BATCH)]
    models,opts,controls,samples = {},{},{},{}
    for k in MODES:
        model,_ = setup(cache,k)
        models[k] = model
        params = [p for p in model.parameters() if p.requires_grad]
        opts[k] = torch.optim.AdamW(params,lr=lr,weight_decay=.01)
        controls[k] = PairwiseBasis(model,opts[k],interval=5) if k=="pairs" else None
        samples[k] = dict(times_ms=[],losses=[])
    for j,(x,t) in enumerate(batches):
        k = j%len(MODES)
        for mode in MODES[k:]+MODES[:k]:
            model,opt,control = models[mode],opts[mode],controls[mode]
            opt.param_groups[0]["lr"] = lr*min(1,(j+1)/5)*(.55+.45*math.cos(math.pi*j/STEPS))
            start = perf_counter()
            opt.zero_grad(set_to_none=True)
            value = F.cross_entropy(model(x).flatten(0,1),t.flatten())
            value.backward()
            torch.nn.utils.clip_grad_norm_(opt.param_groups[0]["params"],1.,error_if_nonfinite=True)
            if control:
                control.observe()
            opt.step()
            if control:
                control.update()
            ms = 1000*(perf_counter()-start)
            if j>=5:
                samples[mode]["times_ms"].append(ms)
            samples[mode]["losses"].append(float(value.detach()))
    for mode,record in samples.items():
        timed = record["times_ms"]
        print(mode,median(timed),mean(timed))
    Path("results/stack-timing.json").write_text(json.dumps(samples,indent=2)+"\n")


if __name__=="__main__":
    main()
