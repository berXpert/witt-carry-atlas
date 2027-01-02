"""Measure incremental coordinate selection cost on pre-fitted models."""
from dataclasses import asdict
import json
from pathlib import Path
from statistics import median
from time import perf_counter

import torch
from wittrank import Corpus
from wittlearn import discover_coordinates
from wittlearn.coordinates import METHODS
from examples.model import reload_model
from examples.coordinates import loss, sample


def run():
    c = Corpus()
    torch.set_num_threads(1)
    torch.optim.AdamW(torch.nn.Linear(2,2).parameters())
    rows = []
    for j,s in enumerate((35,58,81)):
        m,_ = reload_model(f"dist/initial-900-50-{s}.pt")
        cal,_ = sample(c,s+12000,16,12)
        trial,_ = sample(c,s+13000,8,10)
        score,_ = sample(c,s+14000,16,8)
        methods = [("direct",dict(methods=("axes",))),
                   ("search",dict(trial=trial,score=score,methods=METHODS)),
                   ("default",dict(trial=trial,score=score))]
        row = dict(seed=s)
        for name,opts in methods[j:]+methods[:j]:
            start = perf_counter()
            _,report = discover_coordinates(m,loss,cal,seed=s+16000,**opts)
            row[name] = dict(elapsed=perf_counter()-start,report=asdict(report))
            print(s,name,report.chosen,row[name]["elapsed"],flush=True)
        for label in ("search","default"):
            assert row[label]["report"]["chosen"]=="axes"
        rows.append(row)
    Path("results/cost.json").write_text(json.dumps(rows,indent=2)+"\n")
    for k in ("direct","search","default"):
        print(k,median(r[k]["elapsed"] for r in rows))


if __name__=="__main__":
    run()
