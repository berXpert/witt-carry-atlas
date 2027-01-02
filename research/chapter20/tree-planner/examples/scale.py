"""Interventions in a running four-block, width-192 nanochat decoder."""
import argparse
from dataclasses import asdict
import json
from pathlib import Path

import torch
from wittrank import Corpus
from wittplan.training import fit_projections, rebalance_projections_
from examples.scale_model import inputs, train, reload_model, save_model, evaluate, REVISION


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


def run(seed,mode):
    c = Corpus()
    cut = int(mode.rsplit("-",1)[1]) if "-" in mode else 900
    if cut not in (300,600,900):
        raise ValueError("use a saved 300, 600 or 900 update prefix")
    teacher,abc = reload_model(f"dist/scale-{cut}-{seed}.pt")
    assert c.alphabet==abc
    out = dict(seed=seed,mode=mode,cut=cut,revision=REVISION,corpus=c.sha256)
    ranks = {}
    if mode.startswith("dense"):
        student = teacher
    else:
        strategy = "kl" if mode=="fit" else mode.split("-")[0]
        balance = strategy.startswith("balanced")
        if balance:
            strategy = strategy[len("balanced"):] or "fisher"
        keep = {"quarter":.25,"eighth":.125}.get(strategy,.5)
        if strategy in ("quarter","eighth"):
            strategy = "fisher"
        student,details = fit(teacher,c,seed,strategy,keep)
        out["intervention"] = asdict(details)
        ranks = details.ranks
        if balance:
            from time import perf_counter
            from wittalgebra.observe import IOProjection
            with torch.no_grad():
                sample = inputs(*c.batch(16,torch.Generator().manual_seed(seed+7200))[:2])
                old = student(sample)
                ratios = [(m.up.norm()/m.down.norm()).item() for m in student.modules()
                          if isinstance(m,IOProjection)]
                start = perf_counter()
                rebalance_projections_(student)
                out["balance"] = dict(seconds=perf_counter()-start,ratios=ratios)
                new = student(sample)
                out["balance"]["max_abs"] = (old-new).abs().max().item()
                out["balance"]["relative"] = ((old-new).norm()/old.norm()).item()
                assert out["balance"]["relative"]<1e-5
        print(seed,mode,details,flush=True)
    out["initial"] = evaluate(student,c)
    print(seed,mode,"initial",out["initial"],flush=True)
    if cut<900:
        out["middle_train"] = train(student,c,seed+1000,900,.003,start=cut)
        out["middle"] = evaluate(student,c)
    out["train"] = train(student,c,seed+8000,300,.001)
    path = f"dist/scale-{mode}-{seed}.pt"
    save_model(student,abc,path,ranks)
    restored,_ = reload_model(path)
    sample = torch.arange(32).view(1,32)
    torch.testing.assert_close(restored(sample),student(sample),rtol=0,atol=0)
    out["final"] = evaluate(restored,c)
    print(seed,mode,"final",out["final"],flush=True)
    Path(f"results/scale-{mode}-{seed}.json").write_text(json.dumps(out,indent=2)+"\n")


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",type=int,nargs="+",default=[35,58,81])
    cli.add_argument("--modes",nargs="+",default=["fit","dense","energy","fisher","fisher-600","dense-600","fisher-300","dense-300","quarter","eighth","balanced","balancedquarter","balancedeighth","balancedenergy","balanced-600","balanced-300"])
    args = cli.parse_args()
    torch.set_num_threads(1)
    for seed in args.seeds:
        for mode in args.modes:
            run(seed,mode)
