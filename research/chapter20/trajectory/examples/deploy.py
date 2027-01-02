"""Post-training four-bit calibration of the half-share allocation."""
import argparse
from collections import Counter
import json
from pathlib import Path
from time import perf_counter

import torch
from examples import large as lm
from examples.model import reload_model,save_model
from examples.speed import packing
from wittpath.frames import frame_model,install_,materialize,simulate,discover


def run(s,c):
    meta = json.loads(Path(f"results/budget-50-{s}.json").read_text())
    base,tok = reload_model(f"dist/budget-50-{s}.pt")
    assert tok==c.metadata["tokenizer"]
    model = frame_model(base)
    aux = torch.Generator().manual_seed(s+30000)
    for _ in range(16):
        c.batch(lm.BATCH,aux)
    probe = c.batch(lm.BATCH,aux)[0]
    start = perf_counter()
    choice = discover(model,lambda m:m(probe))
    fit_s = perf_counter()-start
    with simulate(model):
        plain = lm.evaluate(model,c)
    install_(model,choice.values)
    with simulate(model):
        tuned = lm.evaluate(model,c)
    deployment = materialize(model)
    assert torch.equal(deployment(probe),base(probe))
    payload = packing(deployment,probe)
    save_model(deployment,tok,f"dist/deploy-{s}.pt",meta["plan"]["ranks"])
    loaded,_ = reload_model(f"dist/deploy-{s}.pt")
    assert torch.equal(loaded(probe),base(probe))
    out = dict(seed=s,params=meta["plan"]["parameters"],fit_s=fit_s,plain=plain,tuned=tuned,
               choices=dict(Counter(choice.methods.values())),payload=payload)
    lm.write(out,f"results/deploy-{s}.json")
    print(s,plain["test"]["ppl"],tuned["test"]["ppl"],payload,flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=[35,58,81,104,127,150])
    args = cli.parse_args()
    torch.set_num_threads(1)
    c = lm.corpus()
    for s in args.seeds:
        run(s,c)
