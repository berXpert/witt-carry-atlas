"""Learn mixed 4/8-bit packs from one training-only probe per seed."""
import argparse
from pathlib import Path
from time import perf_counter

import torch

from examples.large import corpus,write
from examples.model import reload_model
from examples.native_eval import PRIOR,packed_bytes,scores
from wittstep.native import backend,mixed_native_model


def calibrate(model,c,s):
    g = torch.Generator().manual_seed(s+61000)
    x,_ = c.batch(4,g)
    return mixed_native_model(model,lambda m:m(x))


def run(source,c,s):
    model,ident = reload_model(source/"dist"/f"deploy-{s}.pt")
    assert c.metadata["tokenizer"]==ident
    begin = perf_counter()
    mixed,plan = calibrate(model,c,s)
    fit_s = perf_counter()-begin
    assert packed_bytes(mixed)==plan["packed_bytes"]
    out = scores(mixed,c)
    print(s,fit_s,plan["packed_bytes"],out["test"]["ppl"],flush=True)
    write(dict(seed=s,backend=backend(),fit_s=fit_s,plan=plan,metrics=out),
          f"results/native-mixed-{s}.json")


if __name__=="__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--source",type=Path,default=PRIOR)
    p.add_argument("--seeds",type=int,nargs="+",default=[35,58,81,104,127,150])
    args = p.parse_args()
    torch.set_num_threads(1)
    c = corpus()
    backend()
    for s in args.seeds:
        run(args.source,c,s)
