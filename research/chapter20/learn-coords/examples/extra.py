"""Post-hoc comparison at the longer continuation horizon, using no lookahead."""
from dataclasses import asdict
from pathlib import Path
import json
import torch
from wittrank import Corpus

from examples.model import reload_model, train, evaluate, REVISION
from examples.coordinates import sample, loss
from wittlearn import discover_coordinates


def main(seed):
    c = Corpus()
    model,abc = reload_model(f"dist/initial-900-50-{seed}.pt")
    assert abc==c.alphabet
    calibration,ch = sample(c,seed+12000,16,12)
    for steps in (348,360):
        student,info = discover_coordinates(model,loss,calibration,methods=("axes",))
        stats = train(student,c,seed+8000,steps,.001)
        metrics = evaluate(student,c)
        row = dict(seed=seed,mode="axes",revision=REVISION,corpus=c.sha256,updates=steps,
                   calibration=ch,report=asdict(info),train=stats,final=metrics)
        Path(f"results/extra-{steps}-{seed}.json").write_text(json.dumps(row,indent=2)+"\n")
        print(seed,steps,metrics,flush=True)


if __name__=="__main__":
    torch.set_num_threads(1)
    for s in (173,196,219):
        main(s)
