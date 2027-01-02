"""Compile two independently fitted matrices, their product and a shifted inverse."""
import argparse
import gc
import json
from pathlib import Path
from time import perf_counter

import numpy as np
import torch
from witthier.sketch import OrderedTree
from wittprobe import fit_products
from wittalgebra import block_product, inverse_diagonal, snapshot, factorize, compose, multiply, inverse, compress
from examples.wide import hidden, timed, rel, rss, norm_bound


@torch.no_grad()
def pair(n,seed,dtype):
    a,labels = hidden(n,seed,True)
    other,_ = hidden(n,seed+100,True)
    # Independent values, same partition, different column ratios.
    b = OrderedTree(other.projection,np.argsort(labels))
    models,seconds,counts = [],[],[]
    for op in (a,b):
        t = perf_counter()
        model,report = fit_products(op,n,symmetric=True,tie=True,dtype=dtype)
        seconds.append(perf_counter()-t)
        counts.append(report.forward)
        models.append(model)
    return a,b,*models,seconds,counts


@torch.no_grad()
def bench(n,seed):
    a,b,ma,mb,discovery,counts = pair(n,seed,torch.float32)
    x = torch.randn(5,n,generator=torch.Generator().manual_seed(3535+seed))
    target = a(b(x.double()))
    p,q = snapshot(ma),snapshot(mb)
    lazy = compose(p,q)
    row = dict(n=n,seed=seed,discovery=discovery,probes=counts,
               previous_ms=timed(lambda:ma(mb(x[0]))),lazy_ms=timed(lambda:lazy(x[0])),
               lazy_error=rel(lazy(x).double(),target))
    assert row["lazy_error"]<2e-5
    print("pair",n,seed,row,flush=True)
    t = perf_counter()
    local = block_product(p,q)
    row["local_s"] = perf_counter()-t
    row["local_bytes"] = local.nbytes
    row["local_ms"] = timed(lambda:local(x[0]))
    row["local_errors"] = [rel(local(z).double(),ref) for z,ref in zip(x,target)]
    assert max(row["local_errors"])<2e-5
    t = perf_counter()
    diag = local.diagonal()
    row["diagonal_s"] = perf_counter()-t
    t = perf_counter()
    product = local.as_tree()
    row["build_s"] = perf_counter()-t+row["local_s"]
    del local
    row["bytes"] = product.nbytes
    row["ms"] = timed(lambda:product(x[0]))
    row["ranks"] = product.ranks
    row["errors"] = [rel(product(z).double(),ref) for z,ref in zip(x,target)]
    assert max(row["errors"])<2e-5
    print("compiled",row["build_s"],row["ms"],max(row["errors"]),rss(),flush=True)
    row["reductions"] = {}
    if n<=65536:
        for k in [1,2,4,8]:
            t = perf_counter()
            small,loss = compress(product,max_rank=k)
            row["reductions"][k] = dict(seconds=perf_counter()-t,bytes=small.nbytes,
                frobenius=loss.relative_error,ms=timed(lambda:small(x[0])),
                heldout=rel(small(x).double(),target))
            del small
    del product,lazy,mb,q
    gc.collect()
    assert norm_bound(p)<16
    f = factorize(p,shift=16)
    t = perf_counter()
    tree = inverse(f)
    row["inverse_s"] = perf_counter()-t
    t = perf_counter()
    invdiag = inverse_diagonal(f)
    row["invdiag_s"] = perf_counter()-t
    ids = torch.randperm(n,generator=torch.Generator().manual_seed(seed+40))[:4]
    probes = torch.zeros(4,n)
    probes[torch.arange(4),ids] = 1.
    reference_ab = a(b(probes.double()))[torch.arange(4),ids]
    reference_inv = f.solve(probes)[torch.arange(4),ids]
    row["checked_diagonal"] = ids.tolist()
    row["diag_max_abs"] = (diag[ids]-reference_ab).abs().max().item()
    row["invdiag_max_abs"] = (invdiag[ids]-reference_inv).abs().max().item()
    assert max(row["diag_max_abs"],row["invdiag_max_abs"])<1e-5
    row["inverse_bytes"] = tree.nbytes
    row["inverse_ms"] = timed(lambda:tree(x[0]))
    row["solve_ms"] = timed(lambda:f.solve(x[0]))
    row["inverse_residuals"] = []
    for z in x:
        y = tree(z).double()
        row["inverse_residuals"].append(rel(a(y)+16*y,z.double()))
    assert max(row["inverse_residuals"])<2e-5
    row["peak_mib"] = rss()
    print("inverse",row["inverse_s"],row["inverse_ms"],max(row["inverse_residuals"]),rss(),flush=True)
    return row


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--widths",nargs="+",type=int,default=[4096,65536,1048576])
    cli.add_argument("--seeds",nargs="+",type=int,default=[35,58,81])
    args = cli.parse_args()
    torch.set_num_threads(1)
    for n in args.widths:
        for seed in args.seeds:
            gc.collect()
            data = bench(n,seed)
            Path(f"results/compiled-{n}-{seed}.json").write_text(json.dumps(data,indent=2)+"\n")
