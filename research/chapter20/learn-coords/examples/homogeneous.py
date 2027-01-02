"""Change only dense MLP coordinates at the 900-update optimizer reset."""
import argparse
import json
from copy import deepcopy
from pathlib import Path
from time import perf_counter

import torch
from torch.nn import functional as F
from wittrank import Corpus
from examples.model import REVISION,inputs,logits,train,reload_model,evaluate
from wittlearn.homogeneous import reparameterize_mlp_

SEEDS = (35,58,81,104,127,150)
ROOT = Path("results")


def history():
    prev = Path(__file__).resolve().parents[2]/"tree-planner/results"
    if not prev.parent.is_dir():
        prev = Path("../../../../witt-vela-tree-planner/research/chapter20/tree-planner/results")
    rows = [json.loads((prev/f"scale-dense-{s}.json").read_text()) for s in SEEDS]
    (ROOT/"homogeneous-history.json").write_text(json.dumps(rows,indent=2)+"\n")


def loss(m,batch):
    x,y,t = batch
    return F.cross_entropy(logits(m,inputs(x,y)).flatten(0,1),t.flatten())


@torch.no_grad()
def shuffle_(m,original,names,scales,seed):
    """Reassign the same scales among hidden units within each layer."""
    gen = torch.Generator().manual_seed(seed+36000)
    for (a,b),t in zip(names,scales):
        s = t[torch.randperm(len(t),generator=gen)]
        w,v = original.get_submodule(a).weight,original.get_submodule(b).weight
        m.get_submodule(a).weight.copy_(w.double()*s[:,None])
        m.get_submodule(b).weight.copy_(v.double()/s.square())


def trial(seed,mode):
    c = Corpus()
    model,abc = reload_model(f"dist/scale-900-{seed}.pt")
    old = next(r for r in json.loads((ROOT/"homogeneous-history.json").read_text()) if r["seed"]==seed)
    assert abc==c.alphabet and old["corpus"]==c.sha256 and old["revision"]==REVISION
    gen = torch.Generator().manual_seed(seed+16000)
    data = [c.batch(16,gen) for _ in range(8)]
    probe = inputs(*c.batch(16,gen)[:2])
    with torch.no_grad():
        original = model(probe)
    names = [(k+".c_fc",k+".c_proj") for k,_ in model.named_modules() if k.endswith(".mlp")]
    assert len(names)==4
    t = perf_counter()
    if mode=="shuffled":
        original_model = deepcopy(model)
    report = reparameterize_mlp_(model,names,degree=2,
                                 objective="alignment" if mode=="shuffled" else mode,
                                 calibration=data,loss=loss)
    if mode=="shuffled":
        shuffle_(model,original_model,names,report.scales,seed)
        del original_model
    setup = perf_counter()-t
    scales = torch.cat(report.scales)
    with torch.no_grad():
        diff = model(probe)-original
        rel = float(diff.norm()/original.norm())
    assert rel<1e-5
    print(seed,mode,"setup",round(setup,4),"relative",rel,"ratio",report.after/report.before,flush=True)
    stats = train(model,c,seed+8000,300,.001)
    assert stats["windows"]==old["train"]["windows"]
    final = evaluate(model,c)
    assert final["params"]==old["final"]["params"]
    row = dict(seed=seed,mode=mode,revision=REVISION,corpus=c.sha256,train=stats,final=final,
               setup_s=setup,batches=report.batches,degree=report.degree,bound=report.bound,
               relative=rel,max_abs=float(diff.abs().max()),before=report.before,after=None if mode=="shuffled" else report.after,
               count=len(scales),unchanged=int((scales==1).sum()),
               quantiles=torch.quantile(scales,torch.tensor([0,.1,.5,.9,1],dtype=scales.dtype)).tolist())
    if mode=="shuffled":
        row["selected_score"] = report.after
    (ROOT/f"homogeneous-{mode}-{seed}.json").write_text(json.dumps(row,indent=2)+"\n")
    print(seed,mode,"final",final,"dense",old["final"]["test"],flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--history",action="store_true")
    cli.add_argument("--seeds",type=int,nargs="+",default=SEEDS)
    cli.add_argument("--modes",nargs="+",default=["sensitivity","alignment","weights","shuffled"])
    args = cli.parse_args()
    torch.set_num_threads(1)
    if args.history:
        history()
    else:
        for mode in args.modes:
            for s in args.seeds:
                trial(s,mode)
