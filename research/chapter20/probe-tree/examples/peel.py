"""Validate known-order randomized peeling on prior-library matrix products."""
import argparse
import copy
import json
from pathlib import Path
import resource
from statistics import median
import sys
from time import perf_counter

import torch
from witttree import TreeProjection,TreeSVD,levels
from wittprobe.peel import peel


def timed(f):
    f()
    samples = []
    for _ in range(9):
        start = perf_counter()
        f()
        samples.append((perf_counter()-start)*1e3)
    return median(samples)


@torch.no_grad()
def planted(n,seed,sym,dtype=torch.float64):
    """Plant heterogeneous ranks in rectangular slots in the old TreeProjection."""
    torch.manual_seed(seed)
    groups = n//8
    hs = levels(groups)
    width = 6
    p = TreeProjection(n,n,groups,{h:width for h in hs}).to(dtype)
    p.blocks.normal_(std=.5/(8**.5))
    if sym:
        p.blocks.copy_((p.blocks+p.blocks.transpose(-1,-2))*.5)
    truth = {}
    for h in hs:
        edge = p.edges[str(h)]
        size = n//h
        ranks = torch.randint(0,width+1,(h,))
        ranks[0] = width if h>=4 else 3
        if sym:
            ranks[1::2] = ranks[::2]
        truth[h] = tuple(ranks.tolist())
        # Independent low-rank source summaries in each direction.
        edge.down.normal_(std=size**-.5)
        edge.down.mul_((torch.arange(width)[None,:,None]<ranks[:,None,None]))
        edge.up[:,0].normal_(std=size**-.5)
        if sym:
            edge.up[::2,0].copy_(edge.down[::2].transpose(-1,-2))
            edge.down[1::2].copy_(edge.up[1::2,0].transpose(-1,-2))
    return p,truth


def transposed(p):
    q = copy.deepcopy(p)
    q.blocks.copy_(p.blocks.transpose(-1,-2))
    for h,e in p.edges.items():
        q.edges[h].down.copy_(e.up[:,0].transpose(-1,-2))
        q.edges[h].up[:,0].copy_(e.down.transpose(-1,-2))
    return q


@torch.no_grad()
def run(n,seed,sym):
    p,truth = planted(n,seed,sym)
    reverse = None if sym else transposed(p)
    calls = []
    def invoke(f,mode):
        def op(x):
            calls.append((mode,len(x)))
            return f(x)
        return op
    t = perf_counter()
    m = peel(invoke(p,"a"),n,symmetric=sym,
             adjoint=None if sym else invoke(reverse,"t"),
             max_rank=10,seed=2000+seed,max_error=1e-8)
    fit_s = perf_counter()-t
    assert m.ranks==truth
    assert m.report["forward"]==sum(q for key,q in calls if key=="a")
    assert m.report["adjoint"]==sum(q for key,q in calls if key=="t")
    x = torch.randn(5,n,dtype=torch.float64)
    expected = p(x)
    err = (m(x)-expected).norm(dim=1)/expected.norm(dim=1)
    assert float(err.max())<1e-8
    nparams = sum(v.numel() for v in m.parameters())
    charge = lambda h: (n//h)*(1 if sym else 2)
    assert nparams==n*8+sum(charge(h)*sum(v) for h,v in truth.items())
    uniform = n*8 + sum(charge(h)*h*max(v) for h,v in truth.items())
    sweep = [r for values in truth.values() for r in values]
    row = dict(width=n,seed=seed,symmetric=sym,rank_histogram=torch.bincount(
               torch.tensor(sweep),minlength=7).tolist(),all_ranks_correct=True,
               report=m.report,seconds=fit_s,worst_holdout=float(err.max()),
               parameters=nparams,index_bytes=sum(v.element_size()*v.numel() for v in m.buffers()),
               matched_uniform_rank_params=uniform,old_params=sum(t.numel() for t in p.parameters()),
               matvec_ms=timed(lambda:m(x[0])),old_ms=timed(lambda:p(x[0])))
    if n==512:
        w = p.matrix()
        if sym:
            torch.testing.assert_close(w,w.T)
        else:
            torch.testing.assert_close(reverse.matrix(),w.T)
        # Compare to the best uniform-per-level old SVD schedule when charged
        # the same NEW rank storage (and the same symmetry discount if any).
        rbudget = (nparams-n*8)//(n if sym else 2*n)
        baseline = TreeSVD(w,n//8)
        row.update(old_budget=rbudget,old_error=baseline.relative_error(rbudget),
                   full_rel=float((m(torch.eye(n,dtype=w.dtype)).T-w).norm()/w.norm()))
    print(n,seed,sym,m.report["forward"],m.report["adjoint"],fit_s,
          float(err.max()),nparams,flush=True)
    return row


@torch.no_grad()
def controls(seed):
    n = 512
    p,truth = planted(n,seed,True)
    w = p.matrix()
    pert = torch.randn_like(w)
    pert = pert+pert.T
    pert *= w.norm()/pert.norm()
    shuffled = torch.randperm(n)
    x = torch.randn(16,n,dtype=w.dtype)
    rows = []
    for tag,z,cap,rtol in [
        ("clean",w,10,1e-9),("cap2",w,2,1e-9),
        ("shuffled",w[shuffled][:,shuffled],10,1e-9),
        ("noise_001",w+.001*pert,10,1e-9),("noise_01",w+.01*pert,10,1e-9),
        ("noise_001_relaxed",w+.001*pert,10,.01),
        ("noise_01_relaxed",w+.01*pert,10,.1),
        ("iid",pert,10,1e-9)]:
        model = peel(lambda v:v@z.T,n,symmetric=True,max_rank=cap,rtol=rtol,seed=seed+2000)
        expected = x@z.T
        dx = model(x)-expected
        rows.append(dict(seed=seed,name=tag,cap=cap,rtol=rtol,
             forward=model.report["forward"],
             validation=model.report["relative_error"],
             relative=float(dx.norm()/expected.norm()),
             params=sum(v.numel() for v in model.parameters()),
             over_cap=sum(i["over_cap"] for i in model.report["directions"])))
    return rows


if __name__=="__main__":
    args = argparse.ArgumentParser()
    args.add_argument("--sizes",type=int,nargs="+",default=(512,4096,65536))
    args.add_argument("--seeds",type=int,nargs="+",default=(35,58,81))
    opt = args.parse_args()
    torch.set_num_threads(1)
    output = dict(torch=str(torch.__version__),threads=1,leaf=8,holdout=4,
                  rows=[run(n,s,sym) for n in opt.sizes for s in opt.seeds
                        for sym in (True,False)],
                  controls=[r for s in opt.seeds for r in controls(s)])
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    output["peak_bytes"] = rss if sys.platform=="darwin" else rss*1024
    Path("results/peel.json").write_text(json.dumps(output,indent=2)+"\n")
