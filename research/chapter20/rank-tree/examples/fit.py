"""Compare the old flat fitter and sibling ranks without further training."""
import argparse
from pathlib import Path
from statistics import mean

import torch
from wittrank import Corpus, LanguageModel, error_floor, fit, fit_model

from examples.train import GROUPS, evaluate
from witttree.fit import TreeSVD
from witttree.model import projections
from witttree.recovery import RecoveredLM


def synthetic():
    fine = torch.zeros(64,64,dtype=torch.float64)
    for j in range(8):
        fine[j*8,(j^1)*8] = 1.
    for name,w in (("adjacent",fine),("ones",torch.ones_like(fine))):
        flat = fit(w.numpy(),8,1)
        tree = TreeSVD(w,8)
        floor = error_floor(w.numpy(),8,1)
        print(name, "flat", flat.relative_error, "flat floor", floor,
              "tree", tree.relative_error(1), tree.ranks(1))
        if name == "adjacent":
            assert floor >= (6/8)**.5-1e-12 and tree.relative_error(1)<1e-12
        else:
            assert flat.relative_error<1e-12 and tree.relative_error(3)<1e-12
            assert abs(tree.relative_error(1)-(3/8)**.5)<1e-12

    # Plant independent factors in directed rectangles. Input order stays
    # physical within each part. The old fitter expects all parts per group.
    rng = torch.Generator().manual_seed(35)
    for p,o,n in ((1,192,96),(1,96,192),(3,96,96)):
        w = torch.zeros(p,o,n,dtype=torch.float64)
        for h,r in ((2,3),(4,2),(8,1)):
            for j in range(h):
                a = torch.randn(p,o//h,r,dtype=w.dtype,generator=rng)
                b = torch.randn(r,n//h,dtype=w.dtype,generator=rng)
                w.chunk(h,1)[j].chunk(h,2)[j^1].copy_(a@b)
        profile = TreeSVD(w.flatten(0,1),8,parts=p)
        fitted = profile.project(6)
        err = (fitted.matrix().view_as(w)-w).norm()/w.norm()
        flat_order = w.view(p,8,o//8,n).transpose(0,1).reshape(-1,n).numpy()
        print((p,o,n),"flat",fit(flat_order,8,6).relative_error,
              "tree",float(err),fitted.ranks)
        assert fitted.ranks=={2:3,4:2,8:1} and err<1e-12


def score(source,model,corpus):
    num = den = 0.
    for i,name,p in projections(source):
        w = p.matrix().double()
        v = getattr(model.layers[i],name).matrix().double()
        num += (w-v).square().sum().item()
        den += w.square().sum().item()
    test = evaluate(model,corpus,"test")
    assert test["n"]==55712
    return (sum(p.numel() for p in model.parameters()), (num/den)**.5, test["ppl"])


def replay(checkpoints):
    corpus = Corpus()
    rows = {}
    for seed,groups in GROUPS.items():
        dense,alphabet = LanguageModel.load(checkpoints/f"dense-{seed}.pt")
        assert dense.config.width==96 and alphabet==corpus.alphabet
        rows.setdefault("dense",[]).append(score(dense,dense,corpus))
        for tag,gs,rs in (("two",(2,)*5,(8,)*5),("four",(4,)*5,(8,)*5),
                          ("eight",(8,)*5,(8,)*5),("joint",groups,(0,0,20,0,20))):
            flat = score(dense,fit_model(dense,gs,rs),corpus)
            tree = score(dense,RecoveredLM.from_dense(dense,gs,rs),corpus)
            assert flat[0]==tree[0]
            rows.setdefault(tag+" flat",[]).append(flat)
            rows.setdefault(tag+" chosen",[]).append(tree)
            if tag=="two":
                assert abs(flat[1]-tree[1])<1e-6
            else:
                even = score(dense,RecoveredLM.from_dense(dense,gs,rs,even=True),corpus)
                assert even[0]==tree[0] and tree[1]<=even[1]+1e-6
                rows.setdefault(tag+" even",[]).append(even)
    print("case,parameters,mean relative error,mean test PPL,PPL by seed",list(GROUPS))
    for tag,values in rows.items():
        params,err,ppl = zip(*values)
        assert len(set(params))==1
        print(f"{tag},{params[0]},{mean(err):.6f},{mean(ppl):.6f}",
              *(f"{p:.6f}" for p in ppl),sep=",")


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--checkpoints",type=Path,help="previous rank-lm dist directory")
    args = parser.parse_args()
    torch.set_num_threads(1)
    with torch.no_grad():
        synthetic()
        if args.checkpoints:
            replay(args.checkpoints)
