"""Isolated output reconstruction on activations from the earlier Transformers."""
import argparse
import json
from pathlib import Path
from statistics import mean

import torch
from wittrank import LanguageModel,Corpus
from witttree import TreeSVD
from witttree.model import projections

from witthier.activation import fit_active


PREVIOUS = Path(__file__).resolve().parents[2]/"rank-lm"
if not PREVIOUS.is_dir():
    PREVIOUS = Path(__file__).resolve().parents[5]/"witt-vela-rank-lm/research/chapter20/rank-lm"
METHODS = ("plain","diagonal","whiten","active_1","active_16","active_256","reversed")


def moments(model,batches):
    # Preserve the distinct query and memory inputs in cross-attention.
    stats,counts,hooks = {},{},[]
    def track(p,args):
        x = args[0].reshape(-1,p.i).double()
        start = args[1] if len(args)>1 else 0
        stop = args[2] if len(args)>2 else p.parts
        stats[p][start:stop].add_(x.T@x)
        counts[p][start:stop] += len(x)
    for _,_,p in projections(model):
        stats[p] = torch.zeros((p.parts,p.i,p.i),dtype=torch.float64)
        counts[p] = torch.zeros(p.parts,dtype=torch.long)
        hooks.append(p.register_forward_pre_hook(track))
    try:
        for x,y,_ in batches:
            model(x,y)
    finally:
        for hook in hooks:
            hook.remove()
    for p in stats:
        assert (counts[p]>0).all() and counts[p].unique().numel()==1
        stats[p] /= int(counts[p][0])
    return stats


def energy(weight,covariance):
    w = weight.reshape(len(covariance),-1,weight.size(1)).double()
    return float(((w@covariance)*w).sum())


def fit(method,p,g,r,mom):
    args = p.matrix(),g,r
    if method=="plain":
        return TreeSVD(args[0],g,parts=p.parts).project(r)
    count = int(method.split("_")[1]) if method.startswith("active") else 256
    c = mom[count][p].mean(0)
    if method=="diagonal":
        c = torch.diag(c.diag())
    if method=="reversed":
        c = c.flip((0,1))
    return fit_active(*args,c,parts=p.parts,sweeps=0 if method=="whiten" else 4)


def compare(model,layout,calibration,heldout):
    layers = {}
    total = {key:[0.,0.,0.,0.] for key in METHODS}
    for i,name,p in projections(model):
        w = p.matrix().double()
        denom = [float(w.square().sum()),energy(w,calibration[256][p]),energy(w,heldout[p])]
        g,r = layout.groups[i],layout.ranks[i]
        rows = {}
        for key in METHODS:
            projection = fit(key,p,g,r,calibration)
            delta = w-projection.matrix().double()
            numer = [float(delta.square().sum()),energy(delta,calibration[256][p]),
                     energy(delta,heldout[p])]
            if key=="plain":
                params = sum(v.numel() for v in projection.parameters())
            assert params==sum(v.numel() for v in projection.parameters())
            rows[key] = dict(ranks=projection.ranks,relative_valid=(numer[2]/denom[2])**.5)
            total[key] = [a+b for a,b in zip(total[key],numer+[params])]
        layers[f"{i}.{name}"] = dict(denom=denom,rows=rows)
    norm = [sum(d["denom"][j] for d in layers.values()) for j in range(3)]
    scores = {k:dict(params=v[3],relative_weight=(v[0]/norm[0])**.5,
                     relative_train=(v[1]/norm[1])**.5,relative_valid=(v[2]/norm[2])**.5)
              for k,v in total.items()}
    return dict(groups=layout.groups,ranks=layout.ranks,scores=scores,layers=layers)


@torch.no_grad()
def run(previous):
    torch.set_num_threads(1)
    c = Corpus()
    rows = []
    for seed in (35,58,81):
        model,alphabet = LanguageModel.load(previous/"dist"/f"dense-{seed}.pt")
        original,_ = LanguageModel.load(previous/"dist"/f"jointFixed-{seed}.pt")
        assert alphabet==c.alphabet
        batch = c.batch(256,torch.Generator().manual_seed(5000+seed))
        calibration = {size:moments(model,[tuple(t[:size] for t in batch)])
                       for size in (1,16,256)}
        heldout = moments(model,c.batches("valid"))
        result = compare(model,original.config,calibration,heldout)
        rows.append(dict(seed=seed,**result))
        print(seed,*(round(s["relative_valid"],6) for s in result["scores"].values()))
    averages = {k:{metric:mean(row["scores"][k][metric] for row in rows)
                   for metric in ("relative_weight","relative_train","relative_valid")}
                for k in METHODS}
    for name,row in averages.items():
        print(name,*(round(v,6) for v in row.values()))
    Path("results/activation.json").write_text(json.dumps(dict(
        corpus_sha256=c.sha256,calibration_seed_offset=5000,valid_positions=55712,
        ridge=.01,sweeps=4,means=averages,rows=rows),indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--previous",type=Path,default=PREVIOUS)
    run(cli.parse_args().previous)
