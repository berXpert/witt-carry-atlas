"""Ax-only hidden discovery and three independent fitting protocols."""
import argparse
from dataclasses import asdict
import gc
import json
from pathlib import Path
from statistics import median
from time import perf_counter

import numpy as np
import torch
from witthier.sketch import OrderedTree
from witttree import TreeProjection,levels
from wittprobe.forward import reveal
from wittprobe.fit import fit_products


@torch.no_grad()
def hidden(n,seed,symmetric=False):
    """Prior rank-tree factors in float32, promoted for the product service."""
    g = n//8
    torch.manual_seed(seed)
    p = TreeProjection(n,n,g,{h:1 for h in levels(g)})
    for e in p.edges.values():
        e.up.normal_(std=len(p.edges)**-.5)
    if symmetric:
        p.blocks.copy_((p.blocks+p.blocks.transpose(-1,-2))*.5)
        for e in p.edges.values():
            e.up.view(-1).copy_(e.down.view(-1))
    labels = np.random.default_rng(seed+1000).permutation(n)
    return OrderedTree(p.double(),np.argsort(labels)),labels


@torch.no_grad()
def transpose(op):
    """Construct an independent adjoint callback, used only in the adjoint arm."""
    p = op.projection
    other = TreeProjection(p.i,p.o,p.g,p.ranks).double()
    other.blocks.copy_(p.blocks.transpose(-1,-2))
    for src,dst in zip(p.edges.values(),other.edges.values()):
        dst.up.view(-1).copy_(src.down.view(-1))
        dst.down.view(-1).copy_(src.up.view(-1))
    return OrderedTree(other,op.order.numpy())


def median_ms(f):
    f()
    samples = []
    for _ in range(9):
        begin = perf_counter()
        f()
        samples.append(1000*(perf_counter()-begin))
    return median(samples)


@torch.no_grad()
def run(n,seed,symmetric):
    op,labels = hidden(n,seed,symmetric)
    counts = [0,0]
    def forward(x):
        counts[0] += len(x)
        return op(x)
    start = perf_counter()
    plan = reveal(forward,n)
    discovery_s = perf_counter()-start
    assert plan.probes==counts[0] and plan.leaf==8
    hs = levels(n//8)
    detected = labels[plan.order]
    groups = [int((np.ptp(detected.reshape(h,-1)//(n//h),axis=1)==0).sum()) for h in hs]
    assert tuple(groups)==hs
    row = dict(n=n,seed=seed,symmetric=symmetric,seconds=discovery_s,probes=plan.probes,
               depth=len(hs),levels=plan.pivots,calls=plan.calls,leaf=plan.leaf,
               groups=groups,plan_bytes=plan.order.nbytes+sum(u.nbytes for u in plan.directions),
               fits={})
    print(n,seed,symmetric,plan.probes,round(discovery_s,3),flush=True)
    methods = ["symmetric","tied"] if symmetric else (["forward","adjoint"] if n<=4096 else ["adjoint"])
    for mode in methods:
        adjoint = None
        if mode=="adjoint":
            adj = transpose(op)
            def adjoint(x):
                counts[1] += len(x)
                return adj(x)
        before = counts[0]
        start = perf_counter()
        fitted,report = fit_products(forward,n,plan=plan,symmetric=symmetric,tie=mode=="tied",
                                     adjoint=adjoint,seed=seed+2000)
        setup_s = perf_counter()-start
        assert counts[0]-before==report.fit_forward+report.validation and counts[1]==report.fit_adjoint
        x = torch.randn(1,n,generator=torch.Generator().manual_seed(9355+seed))
        size = sum(t.numel()*t.element_size() for t in fitted.state_dict().values())
        result = dict(seconds=setup_s,storage=size,ms=median_ms(lambda:fitted(x)),**asdict(report))
        if n<=512:
            matrix = op(torch.eye(n,dtype=torch.float64))
            diff = matrix-fitted(torch.eye(n)).double()
            result["relative_frobenius"] = float(diff.norm()/matrix.norm())
            mat = matrix.float().contiguous()
            result["dense_ms"] = median_ms(lambda:x@mat)
        row["fits"][mode] = result
        print(mode,report.forward,report.fit_adjoint,max(report.relative_errors),
              round(setup_s,3),round(result["ms"],3),flush=True)
        del fitted
    return row


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--widths",type=int,nargs="+",default=[256,4096,65536,1048576])
    cli.add_argument("--seeds",type=int,nargs="+",default=[35,58,81])
    cli.add_argument("--modes",nargs="+",choices=["square","symmetric"],default=["square","symmetric"])
    args = cli.parse_args()
    torch.set_num_threads(1)
    for n in args.widths:
        for seed in args.seeds:
            for name in args.modes:
                gc.collect()
                row = run(n,seed,name=="symmetric")
                Path(f"results/products-{n}-{name}-{seed}.json").write_text(json.dumps(row,indent=2)+"\n")
