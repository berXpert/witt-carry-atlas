"""Prior rank-one control, two coupled fields, approximate and periodic cases."""
from dataclasses import asdict
import json
from pathlib import Path

import numpy as np
import torch
from witttree import TreeProjection,levels
from witthier.sketch import OrderedTree
from wittprobe import fit_products,peel
from wittalgebra import snapshot, Tree
from wittplan.nested import reduce_family
from wittplan.sequence import profile_chain
from examples.chain import acquire,Diffusion,repeat,relative,bench


@torch.no_grad()
def prior(n,seed,offset):
    torch.manual_seed(seed+offset)
    g = n//8
    tree = TreeProjection(n,n,g,{h:1 for h in levels(g)})
    for e in tree.edges.values():
        e.up.normal_(std=len(tree.edges)**-.5)
    tree.blocks.copy_((tree.blocks+tree.blocks.mT)*.5)
    for e in tree.edges.values():
        e.up.view(-1).copy_(e.down.view(-1))
    labels = np.random.default_rng(seed+1000).permutation(n)
    src = OrderedTree(tree.double(),np.argsort(labels))
    return fit_products(src,n,symmetric=True,tie=True,seed=seed+2000)[0]


def coupled(n,seed):
    diffuse = Diffusion(n//2,seed)
    c = .12 if seed<100 else -.09
    def op(x):
        u,v = x[...,::2],x[...,1::2]
        return torch.stack((.90*diffuse(u)+c*v,c*u+.72*v),dim=-1).flatten(-2)
    return op


def distort(a,eps,seed):
    a = snapshot(a)
    z = torch.randn(a.leaves.shape,generator=torch.Generator().manual_seed(seed))
    # A position-dependent local loss, keeping the cross-group terms fixed.
    blocks = a.leaves.clone()
    blocks.diagonal(dim1=1,dim2=2).sub_(eps*z[:,0].abs())
    return Tree(blocks,a.edges,a.order)


class Periodic:
    """A short asymmetric transport stencil with periodic boundaries."""
    def __init__(self,weight):
        self.weight = weight
        self.nbytes = 0  # no deployed tensors

    def __call__(self,x):
        return (1-self.weight)*x+self.weight*x.roll(1,dims=-1)


def choose(ops,probes,heldout,*,ranks=(1,2),repeat_count=4):
    cat = profile_chain(ops,probes,repeat=repeat_count,ranks=ranks,periodic=True,
                        max_error=None,repeats=9)
    target = repeat(*ops,heldout,repeat_count)
    choices = []
    for budget in (1,1000):
        for rtol in (1e-5,.01):
            win = cat.choose(calls=budget,rtol=rtol)
            fresh = win(heldout)
            err = ((fresh-target).norm(dim=1)/target.norm(dim=1)).max().item()
            choices.append(dict(calls=budget,rtol=rtol,name=win.name,error=err,
                                actual_ms=bench(lambda:win(heldout[0]))))
    return dict(records=[asdict(r) for r in cat.records],search_s=cat.search_s,choices=choices)


@torch.no_grad()
def trial(n,seed):
    gen = torch.Generator().manual_seed(9000+seed)
    x = torch.randn(24,n,generator=gen)
    probes,holdout = x[:8],x[8:]
    a,b = [acquire(Diffusion(n,s),n,s)[0] for s in (seed,seed+100)]
    control = {}
    for eps in (0.,.0001,.001,.01,.05):
        p,q = (distort(op,eps,seed+j) for j,op in enumerate((a,b)))
        fit = reduce_family([p,q],max_rank=1,max_error=None)
        u,v = fit.operators
        errs = {}
        for steps in (1,4,16):
            approx = (u@v).power(steps)
            errs[steps*2] = relative(approx(holdout),repeat(p,q,holdout,steps))
        control[str(eps)] = dict(loss=fit.relative_errors,steps=errs)
    general = [prior(n,seed,d) for d in (0,100)]
    prior_loss = {}
    for rank in (1,2,4,8,16):
        fit = reduce_family(general,max_rank=rank,max_error=None)
        u,v = fit.operators
        prior_loss[rank] = dict(frobenius=fit.relative_errors,
             pair=relative((u@v)(holdout),general[0](general[1](holdout))),
             nbytes=fit.nbytes,ranks=fit.level_ranks)
    sources = [coupled(n,s) for s in (seed,seed+100)]
    peeled = [peel(op,n,leaf=16,symmetric=True,max_rank=1,max_error=1e-8,
                   seed=seed+5000+i) for i,op in enumerate(sources)]
    misses = reduce_family(peeled,max_rank=2,closure=False,max_error=None)
    closed = reduce_family(peeled,max_rank=2,max_error=1e-7)
    assert set(closed.level_ranks)=={2}
    expected = repeat(*sources,holdout.double())
    diffs = []
    for run in (misses,closed):
        u,v = run.operators
        diffs.append(dict(frobenius=run.relative_errors,ranks=run.level_ranks,
                          chain=relative((u@v).power(4)(holdout.double()),expected)))
    assert diffs[1]["chain"]<1e-7 and diffs[0]["chain"]>.01
    choices = {"diffusion":choose((a,b),probes,holdout),
               "prior":choose(general,probes,holdout,ranks=(1,4)),
               "loss":choose([distort(op,.001,seed+j) for j,op in enumerate((a,b))],probes,holdout),
               "coupled":choose(peeled,probes.double(),holdout.double()),
               "periodic":choose([Periodic(.15),Periodic(.35)],probes,holdout,ranks=(),repeat_count=16)}
    print(seed,control["0.001"],diffs,flush=True)
    print({k:[z["name"] for z in info["choices"]] for k,info in choices.items()},flush=True)
    return dict(n=n,seed=seed,perturbations=control,prior=prior_loss,coupled=diffs,planner=choices)


if __name__=="__main__":
    torch.set_num_threads(1)
    for seed in (35,58,81):
        data = trial(4096,seed)
        Path(f"results/controls-{seed}.json").write_text(json.dumps(data,indent=2)+"\n")
