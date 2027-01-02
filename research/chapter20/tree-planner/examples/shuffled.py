"""Recover groups and compile an alternating sequence without knowing their order."""
import argparse
import gc
import json
from pathlib import Path
import resource
import sys
from time import perf_counter

import numpy as np
import torch

from examples.chain import Diffusion, repeat, bench, relative
from wittplan.nested import reduce_family
from wittplan.uniform import discover_uniform


def scramble(op,ids,inv):
    return lambda x: op(x.index_select(-1,ids)).index_select(-1,inv)


def fp32(op):
    op.total = op.total.float()
    op.rates = [r.float() for r in op.rates]
    op.path = op.path.float()
    return op


@torch.no_grad()
def trial(n,seed):
    gen = torch.Generator().manual_seed(seed+4000)
    ids = torch.randperm(n,generator=gen)
    inv = ids.argsort()
    fits,discovery,refs,single = [],[],[],[]
    for s in (seed,seed+100):
        f = scramble(Diffusion(n,s),ids,inv)
        refs.append(f)
        single.append(scramble(fp32(Diffusion(n,s)),ids,inv))
        start = perf_counter()
        op,report = discover_uniform(f,n,seed=s+5000)
        elapsed = perf_counter()-start
        labels = inv[op.order].numpy()
        # Internal child swaps and within-leaf permutations are immaterial.
        for d in range(1,report.depth+1):
            size = n//2**d
            assert not np.ptp(labels.reshape(-1,size)//size,axis=1).any()
        fits.append(op)
        discovery.append(dict(seconds=elapsed,probes=report.probes,levels=report.depth,
                              check_errors=report.relative_errors,groups_exact=True))
    t = perf_counter()
    fit = reduce_family(fits,max_rank=1)
    a,b = fit.operators
    product = (a@b).power(4)
    compile_s = perf_counter()-t
    errors = []
    for _ in range(5):
        x = torch.randn(n,generator=gen)
        ref = repeat(*refs,x.double())
        row = dict(compiled=relative(product(x),ref),uniform=relative(repeat(*fits,x),ref),
                   source=relative(repeat(*single,x),ref))
        assert max(row.values())<1e-5
        errors.append(row)
    ms = dict(compiled=bench(lambda:product(x)),uniform=bench(lambda:repeat(*fits,x)),
              source=bench(lambda:repeat(*single,x)))
    print(n,seed,[d["seconds"] for d in discovery],compile_s,ms,flush=True)
    return dict(n=n,seed=seed,discovery=discovery,compile_s=compile_s,ms=ms,errors=errors,
                uniform_bytes=sum(f.nbytes for f in fits),compiled_bytes=product.nbytes,
                peak_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/(2**20 if sys.platform=="darwin" else 1024))


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--widths",type=int,nargs="+",default=[4096,65536,1048576])
    cli.add_argument("--seeds",type=int,nargs="+",default=[35,58,81])
    args = cli.parse_args()
    torch.set_num_threads(1)
    for n in args.widths:
        for seed in args.seeds:
            gc.collect()
            row = trial(n,seed)
            Path(f"results/shuffled-{n}-{seed}.json").write_text(json.dumps(row,indent=2)+"\n")
