"""Jointly discover two diffusion maps from their actions, then compile a chain."""
import argparse
import gc
import json
from pathlib import Path
import resource
from statistics import median
import sys
from time import perf_counter

import torch
from witthier.sketch import OrderedTree
from wittprobe import SymmetricTree,peel
from wittalgebra import factorize
from wittplan.nested import reduce_family


class Diffusion:
    """Two kinds of neighbors. A weighted path locally, uniform across siblings."""
    def __init__(self,n,seed):
        if n<16 or n&(n-1):
            raise ValueError("use power of two >=16")
        rng = torch.Generator().manual_seed(seed)
        g = n//8
        self.path = .03+.10*torch.rand(g,7,generator=rng,dtype=torch.double)
        depth = g.bit_length()-1
        self.rates = []
        for j in range(depth):
            w = (.06+.08*torch.rand(1<<j,generator=rng,dtype=torch.double))/depth
            self.rates.append(w.repeat_interleave(2))
        self.total = sum(w.repeat_interleave(g//len(w)) for w in self.rates)

    def __call__(self,x):
        z = x.reshape(-1,len(self.path),8)
        delta = z.diff(dim=2)*self.path
        y = (1-self.total[:,None])*z
        y[:,:,:-1] += delta
        y[:,:,1:] -= delta
        # Accumulate coarse external fields at the leaf scale.
        means = [z.mean(2)]
        for _ in self.rates[1:]:
            means.append(means[-1].reshape(len(z),-1,2).mean(-1))
        field = z.new_zeros(len(z),1)
        for w,m in zip(self.rates,reversed(means)):
            field = field.repeat_interleave(2,dim=1)+m.reshape(len(z),-1,2).flip(2).reshape_as(m)*w
        return (y+field[:,:,None]).reshape_as(x)


def repeat(a,b,x,count=4):
    for _ in range(count):
        x = a(b(x))
    return x


def bench(fn,runs=7):
    fn()
    times = []
    for _ in range(runs):
        t = perf_counter()
        fn()
        times.append(1000*(perf_counter()-t))
    return median(times)


def relative(x,y):
    return float((x.double()-y.double()).norm()/y.double().norm())


@torch.no_grad()
def acquire(op,n,seed):
    t = perf_counter()
    fitted = peel(op,n,leaf=8,symmetric=True,max_rank=1,seed=seed+2000,max_error=1e-7)
    secs = perf_counter()-t
    # Match the previous study's tied float32 format when the level ranks are one.
    projected = fitted.to_projection().float()
    packed = SymmetricTree(OrderedTree(projected,torch.arange(n)))
    return packed,dict(seconds=secs,probes=fitted.report["forward"],
                       error=fitted.report["max_relative_error"])


@torch.no_grad()
def trial(n,seed):
    first,second = Diffusion(n,seed),Diffusion(n,seed+100)
    a,fa = acquire(first,n,seed)
    b,fb = acquire(second,n,seed+100)
    print(n,seed,"acquired",fa,fb,flush=True)
    t = perf_counter()
    joint = reduce_family([a,b],max_rank=4)
    fit = perf_counter()-t
    assert set(joint.level_ranks)=={1}
    x,y = joint.operators
    t = perf_counter()
    pair = x@y
    build2 = perf_counter()-t
    t = perf_counter()
    chain = pair.power(4)
    build8 = perf_counter()-t+build2
    t = perf_counter()
    solve = x.inverse()
    buildsolve = perf_counter()-t
    t = perf_counter()
    f = factorize(a)
    factor_s = perf_counter()-t
    print(n,seed,"fit",fit,"chain",build8,"solver",buildsolve,flush=True)
    rng = torch.Generator().manual_seed(seed+3000)
    errs = []
    for _ in range(5):
        v = torch.randn(n,generator=rng)
        ref = repeat(first,second,v.double())
        actual = chain(v)
        reverse = second(first(v.double()))
        errs.append(dict(chain=relative(actual,ref),old=relative(repeat(a,b,v),ref),
                         pair=relative(pair(v),first(second(v.double()))),
                         commutator=relative(first(second(v.double())),reverse),
                         inverse=relative(first(solve(v).double()),v),
                         prior_inverse=relative(first(f.solve(v).double()),v)))
    assert all(max(row[k] for k in row if k!="commutator")<1e-4 for row in errs)
    ms = {name:bench(fn) for name,fn in (
        ("packed_pair",lambda:a(b(v))),("original",lambda:repeat(first,second,v.double())),
        ("packed",lambda:repeat(a,b,v)),("reduced",lambda:chain(v)),
        ("reduced_pair",lambda:pair(v)),("solve",lambda:solve(v)),("prior_solve",lambda:f.solve(v)))}
    if n<=4096:
        # Form dense float32 controls once. Both maps are symmetric.
        def dense(op):
            rows = torch.empty(n,n)
            for start in range(0,n,128):
                end = min(n,start+128)
                inputs = torch.zeros(end-start,n,dtype=torch.double)
                inputs[:,start:end] = torch.eye(end-start)
                rows[start:end] = op(inputs)
            return rows
        A,B = dense(first),dense(second)
        ms["torch_chain"] = bench(lambda:repeat(lambda z:A@z,lambda z:B@z,v))
        na,nb,nv = A.numpy(),B.numpy(),v.numpy()
        ms["numpy_chain"] = bench(lambda:repeat(lambda z:na@z,lambda z:nb@z,nv))
        assert relative(repeat(lambda z:A@z,lambda z:B@z,v),ref)<1e-5
    info = dict(n=n,seed=seed,acquisition=[fa,fb],fit_s=fit,build2_s=build2,
                build8_s=build8,buildsolve_s=buildsolve,prior_factor_s=factor_s,
                bytes_two=joint.nbytes,bytes_chain=chain.nbytes,basis_bytes=chain.basis.nbytes,
                coefficient_bytes=chain.coefficient_bytes,prior_factor_bytes=f.nbytes,
                prior_single_bytes=sum(t.numel()*t.element_size() for t in a.state_dict().values()),
                errors=errs,ms=ms,ranks=joint.level_ranks,frobenius=joint.relative_errors,
                peak_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/(2**20 if sys.platform=="darwin" else 1024))
    print(n,seed,ms,"worst",max(z["chain"] for z in errs),"peak",info["peak_mib"],flush=True)
    return info


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--widths",type=int,nargs="+",default=[256,1024,4096,65536,1048576])
    cli.add_argument("--seeds",type=int,nargs="+",default=[35,58,81])
    args = cli.parse_args()
    torch.set_num_threads(1)
    for n in args.widths:
        for seed in args.seeds:
            gc.collect()
            row = trial(n,seed)
            Path(f"results/chain-{n}-{seed}.json").write_text(json.dumps(row,indent=2)+"\n")
