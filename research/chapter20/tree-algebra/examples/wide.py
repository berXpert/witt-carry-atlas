"""Same shuffled hidden operator as the previous symmetric product experiment."""
import argparse
from dataclasses import asdict
import gc
import json
from pathlib import Path
import resource
from statistics import median
import sys
from time import perf_counter

import numpy as np
import torch
from witthier.sketch import OrderedTree
from witttree import TreeProjection,levels
from wittprobe import fit_products
from wittalgebra import snapshot,factorize


def rss():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/(2**20 if sys.platform=="darwin" else 1024)


def rel(x,y):
    return float((x-y).norm()/y.norm().clamp_min(1e-300))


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


def timed(f):
    f()
    samples = []
    for _ in range(9):
        begin = perf_counter()
        f()
        samples.append(1000*(perf_counter()-begin))
    return median(samples)


def norm_bound(a):
    return (a.leaves.norm(dim=(-2,-1)).max().item()+
            sum((u.norm(dim=(1,2))*v.norm(dim=(1,2)).reshape(-1,2).flip(1).flatten()).max().item()
                for u,v in a.edges.values()))


@torch.no_grad()
def trial(n,seed,precision):
    op,labels = hidden(n,seed,True)
    dtype = getattr(torch,precision)
    t = perf_counter()
    m,report = fit_products(op,n,symmetric=True,tie=True,seed=seed+2000,dtype=dtype)
    discovery = perf_counter()-t
    detected = labels[m.order.numpy()]
    assert all(np.all(np.ptp(detected.reshape(h,-1)//(n//h),axis=1)==0) for h in levels(n//8))
    print(n,seed,precision,"fit",round(discovery,3),report.forward,flush=True)
    t = perf_counter()
    a = snapshot(m)
    prep = perf_counter()-t
    shift = 16.
    bound = norm_bound(a)
    assert bound<shift
    t = perf_counter()
    f = factorize(a,shift=shift)
    setup = perf_counter()-t
    assert f.sign==1
    generator = torch.Generator().manual_seed(9000+seed)
    solution_errors, residuals, product_errors = [],[],[]
    for _ in range(5):
        truth = torch.randn(n,generator=generator,dtype=torch.float64)
        rhs = op(truth)+shift*truth
        x = f.solve(rhs.to(dtype))
        solution_errors.append(rel(x.double(),truth))
        residuals.append(rel(op(x.double())+shift*x.double(),rhs))
        product_errors.append(rel(a(a(truth.to(dtype))).double(),op(op(truth))))
    assert max(residuals+solution_errors+product_errors)<(1e-5 if precision=="float32" else 1e-7)
    b = rhs.to(dtype)
    times = {"previous_ms":timed(lambda:m(b)), "tree_ms":timed(lambda:a(b)),
             "previous_square_ms":timed(lambda:m(m(b))), "square_ms":timed(lambda:a(a(b))),
             "solve_ms":timed(lambda:f.solve(b))}
    out = dict(n=n,seed=seed,precision=precision,shift=shift,bound=bound,setup=setup,
               discovery=discovery,prep=prep,report=asdict(report),probes=report.forward,
               packed_bytes=sum(t.numel()*t.element_size() for t in m.state_dict().values()),
               tree_bytes=a.nbytes,solver_bytes=f.nbytes,logabs=f.logabsdet,
               solution_errors=solution_errors,residuals=residuals,product_errors=product_errors,
               peak_mib=rss(),**times)
    print(n,seed,precision,"solver",round(setup,3),times,"errors",max(residuals),max(product_errors),
          "peak",round(rss()),flush=True)
    return out


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--widths",nargs="+",type=int,default=[65536,1048576])
    cli.add_argument("--seeds",nargs="+",type=int,default=[35,58,81])
    cli.add_argument("--precision",choices=("float32","float64"),default="float32")
    args = cli.parse_args()
    torch.set_num_threads(1)
    for n in args.widths:
        for seed in args.seeds:
            gc.collect()
            row = trial(n,seed,args.precision)
            Path(f"results/wide-{args.precision}-{n}-{seed}.json").write_text(json.dumps(row,indent=2)+"\n")
