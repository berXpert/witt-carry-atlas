"""Interventions in a running four-block, width-192 nanochat decoder."""
import argparse
from dataclasses import asdict
import json
from pathlib import Path

import torch
from wittrank import Corpus
from wittplan.training import fit_projections
from examples.model import inputs, reload_model, save_model, REVISION


def fit(teacher,c,seed,method,keep):
    modules = {name:m for name,m in teacher.named_modules() if
               name.startswith("transformer.h.") and name.endswith((".c_q",".c_k",".c_v",".c_fc",".c_proj"))}
    assert len(modules)==24
    gen = torch.Generator().manual_seed(seed+4000)
    data = [inputs(*c.batch(16,gen)[:2]) for _ in range(16)]
    probe = inputs(*c.batch(32,gen)[:2])
    budget = int(sum(m.in_features*m.out_features for m in modules.values())*keep)
    return fit_projections(teacher,modules,data,probe,budget,method=method,seed=seed+5000,
                           rank_step=8,select=lambda z:z[:,-32:])


def prepare(seed,cut,percent):
    c = Corpus()
    teacher,abc = reload_model(f"dist/scale-{cut}-{seed}.pt")
    assert abc==c.alphabet
    student,info = fit(teacher,c,seed,"fisher",percent/100)
    label = f"initial-{cut}-{percent}-{seed}"
    save_model(student,abc,"dist/"+label+".pt",info.ranks)
    result = dict(seed=seed,cut=cut,percent=percent,revision=REVISION,corpus=c.sha256,fit=asdict(info))
    Path("results/"+label+".json").write_text(json.dumps(result,indent=2)+"\n")
    print(label,info.selected_parameters,flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=[35,58,81,104,127,150])
    cli.add_argument("--cut",type=int,default=900)
    cli.add_argument("--percent",type=int,default=50)
    args = cli.parse_args()
    torch.set_num_threads(1)
    for seed in args.seeds:
        prepare(seed,args.cut,args.percent)
