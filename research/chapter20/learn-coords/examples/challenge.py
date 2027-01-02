"""Fresh seeds for the late, half-budget transfer and extra-update control."""
import argparse
from pathlib import Path
import json
from time import perf_counter

import torch
from wittrank import Corpus
from wittplan import rebalance_projections_
from examples.model import reload_model, train, evaluate, REVISION
from examples import prepare, prefix, coordinates


def run(seed):
    c = Corpus()
    prefix.run(seed)
    prepare.prepare(seed,900,50)
    for label,path,updates in (("dense",f"scale-900-{seed}",300),
                               ("long",f"initial-900-50-{seed}",360)):
        m,abc = reload_model(f"dist/{path}.pt")
        assert c.alphabet==abc
        start = perf_counter()
        if label=="long":
            rebalance_projections_(m)
        setup = perf_counter()-start
        stats = train(m,c,seed+8000,updates,.001)
        metrics = evaluate(m,c)
        record = dict(seed=seed,mode=label,revision=REVISION,corpus=c.sha256,updates=updates,
                      setup=setup,train=stats,final=metrics)
        Path(f"results/challenge-{label}-{seed}.json").write_text(json.dumps(record,indent=2)+"\n")
        print(label,seed,metrics,flush=True)
    coordinates.run(seed,900,50,["auto","balanced","axes"])


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=[173,196,219])
    args = cli.parse_args()
    torch.set_num_threads(1)
    for seed in args.seeds:
        run(seed)
