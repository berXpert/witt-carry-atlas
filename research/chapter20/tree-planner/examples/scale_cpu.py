"""Paired CPU inference and rank-search timings, separate from training."""
import json
from pathlib import Path
import platform
from time import perf_counter
from statistics import median

import torch
from wittrank import Corpus
from examples.scale import fit
from examples.scale_model import inputs, reload_model


MODES = ["dense","fit","energy","fisher","quarter","eighth",
         "balanced","balancedquarter","balancedeighth"]


def benchmark(seed):
    text = Corpus()
    model,_ = reload_model(f"dist/scale-900-{seed}.pt")
    # Both searches start from the same teacher. Drop temporary students.
    searches = {}
    for method,mode in [("kl","fit"),("fisher","fisher"),("energy","energy")]:
        _,info = fit(model,text,seed,method,.5)
        record = json.loads(Path(f"results/scale-{mode}-{seed}.json").read_text())
        assert info.ranks==record["intervention"]["ranks"]
        searches[method] = dict(fit=info.fit_seconds,search=info.search_seconds)
    print("search",seed,searches,flush=True)
    x,y,_ = text.batch(16,torch.Generator().manual_seed(42))
    z = inputs(x,y)
    checkpoints = {key:reload_model(f"dist/scale-{key}-{seed}.pt")[0] for key in MODES}
    samples = {key:{str(b):[] for b in (1,16)} for key in MODES}
    # Profile after warmup with a cyclic order. Every arm appears in every
    # position once for each batch size.
    with torch.no_grad():
        for size in (1,16):
            batch = z[:size]
            for model in checkpoints.values():
                model(batch)
                model(batch)
            for i in range(len(MODES)):
                for key in MODES[i:]+MODES[:i]:
                    start = perf_counter()
                    checkpoints[key](batch)
                    samples[key][str(size)].append(1000*(perf_counter()-start))
    return dict(seed=seed,machine=platform.machine(),torch=str(torch.__version__),
                threads=torch.get_num_threads(),searches=searches,ms=samples)


if __name__=="__main__":
    torch.set_num_threads(1)
    for seed in (35,58,81):
        row = benchmark(seed)
        print(seed,{k:round(median(v["16"]),3) for k,v in row["ms"].items()},flush=True)
        Path(f"results/scale-cpu-{seed}.json").write_text(json.dumps(row,indent=2)+"\n")
