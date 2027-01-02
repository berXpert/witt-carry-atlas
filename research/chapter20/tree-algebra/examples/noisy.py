"""Shuffled matrices with fixed Gaussian perturbations, sampled once per entry."""
import argparse
from pathlib import Path
from statistics import median
import json
import numpy as np
import torch
from wittprobe import fit_ranked
from witthier.robust import fit_noisy
from wittalgebra.noisy import fit_noisy_ranked
from witttree import TreeProjection, levels
from time import perf_counter

@torch.no_grad()
def planted(width,seed,cap=4):
    torch.manual_seed(seed)
    n,g = width,width//8
    hs = levels(g)
    rng = np.random.default_rng(seed+1000)
    source = TreeProjection(n,n,g,{h:cap for h in hs})
    directed = {}
    for j,h in enumerate(hs):
        e = source.edges[str(h)]
        e.up.normal_(std=1./(cap*len(hs))**.5)
        rr = rng.integers(1,cap+1,h) if cap>1 else np.ones(h,dtype=int)
        if cap>1 and j<3:
            rr[:] = [2,3,4][j]
        directed[h] = rr
        e.up.mul_(torch.from_numpy(np.arange(cap)[None,:]<rr[:,None])[:,None,None,:])
    labels = rng.permutation(n)
    clean = source.matrix()[labels][:,labels].contiguous().double().numpy()
    epsilon = torch.randn((n,n),dtype=torch.double,generator=torch.Generator().manual_seed(seed+3000)).numpy()
    epsilon *= np.linalg.norm(clean)/np.linalg.norm(epsilon)
    return clean,epsilon,labels,directed

class Reader:
    def __init__(self,matrix):
        self.matrix = matrix
        self.mask = np.zeros_like(matrix,dtype=bool)
        self.count = 0

    def __call__(self,i,j):
        out = self.matrix[i,j]
        self.mask[i,j] = True
        self.count += out.size
        return out


def timed(f):
    f()
    times = []
    for _ in range(9):
        start = perf_counter()
        f()
        times.append((perf_counter()-start)*1e3)
    return median(times)


def size(model):
    return sum(v.numel()*v.element_size() for v in model.state_dict().values())


def relative(pred,truth):
    return float(np.linalg.norm(pred-truth)/np.linalg.norm(truth))


@torch.no_grad()
def run(n,seed,cap,estimate=False):
    clean,eps,labels,directed = planted(n,seed,cap)
    x = torch.randn(16,n,dtype=torch.double,generator=torch.Generator().manual_seed(seed+2000)).numpy()
    ref = x@clean.T
    z = torch.from_numpy(x.astype("float32"))
    rows = []
    for noise in ((.001,.01,.05,.1) if n<=1024 and cap==4 else (.01,.1) if cap==1 else (.01,.05)):
        matrix = clean+noise*eps
        sigma = noise*np.linalg.norm(clean)/n
        dense = matrix.astype("float32")
        w = torch.from_numpy(dense)
        dense_stats = dict(dense_torch_ms=timed(lambda:w@z[0]),
                           dense_np_ms=timed(lambda:dense@z[0].numpy()),
                           dense_bytes=dense.nbytes,dense_clean_error=relative(x@matrix.T,ref))
        methods = ["mixed"]
        if n==512:
            if noise==.001:
                methods += ["previous_exact","previous_clean"]
            if noise==.01:
                methods += ["no_repair","previous_robust","under_cap","under_sigma","over_sigma","random"]
        if cap==1:
            methods += ["previous_robust"]
        if estimate:
            methods = ["auto"]
        for method in methods:
            reader = Reader(clean if method=="previous_clean" else matrix)
            if method=="random":
                reader = Reader(np.random.default_rng(seed).normal(size=matrix.shape))
            row = dict(width=n,cap=cap,seed=seed,noise=0. if method=="previous_clean" else noise,
                       method=method,sigma=float(sigma),**dense_stats)
            row["noisy_target_relative_noise"] = noise
            if method=="previous_clean" or method=="random":
                row.pop("dense_clean_error")
            rows.append(row)
            begin = perf_counter()
            try:
                if method.startswith("previous_"):
                    if method=="previous_robust":
                        fit = fit_noisy(reader,n)
                    else:
                        fit = fit_ranked(reader,n,max_rank=cap,seed=seed+2000)
                else:
                    settings = dict(max_rank=cap-1 if method=="under_cap" else cap,
                                    sigma=sigma*{"over_sigma":1.25,"under_sigma":.75}.get(method,1.),
                                    seed=seed+2000,repair=method!="no_repair")
                    row["requested_sigma"] = float(settings["sigma"])
                    if estimate:
                        settings["sigma"] = None
                        row["requested_sigma"] = None
                    row["probes"] = 48
                    try:
                        fit = fit_noisy_ranked(reader,n,**settings)
                    except ValueError as e:
                        if method not in ("mixed","auto"):
                            raise
                        row.update(initial_rejection=str(e),initial_count=reader.count,probes=96)
                        fit = fit_noisy_ranked(reader,n,probes=96,**settings)
                    row["fit_sigma"] = fit.noise_sigma
                    assert fit.requests==reader.count-row.get("initial_count",0)
                    if row["probes"]==48:
                        assert fit.requests==reader.mask.sum()
            except ValueError as e:
                row.update(rejected=str(e),fit_s=perf_counter()-begin,
                           requests=reader.count,distinct=int(reader.mask.sum()))
                print(n,seed,cap,noise,method,"rejected",e,flush=True)
                continue
            row.update(fit_s=perf_counter()-begin,requests=reader.count,distinct=int(reader.mask.sum()))
            order = labels[fit.order.numpy()]
            good,matched = 0,0
            for h,ranks in directed.items():
                a = order.reshape(h,-1)//(n//h)
                ok = (a==a[:,:1]).all(1)
                good += int(ok.sum())
                rr = fit.inferred[h] if hasattr(fit,"inferred") else np.ones(h,dtype=np.int64)
                matched += int((ok&(rr==ranks[a[:,0]])).sum())
            pred = fit(z).numpy()
            row.update(total_groups=sum(directed),correct_groups=good,matched_ranks=matched,
                       product_clean=relative(pred,ref),product_noisy=relative(pred,x@matrix.T),
                       fitted_bytes=size(fit),fitted_ms=timed(lambda:fit(z[0])))
            if hasattr(fit,"compact"):
                small = fit.compact()
                torch.testing.assert_close(fit(z),small(z))
                row.update(compact_bytes=size(small),compact_ms=timed(lambda:small(z[0])))
                if n==512 and method=="mixed" and noise==.01:
                    k = size(small)//(8*n)
                    start = perf_counter()
                    u,s,v = torch.linalg.svd(w,full_matrices=False)
                    left,right = (u[:,:k]*s[:k]).contiguous(),v[:k].clone()
                    row.update(svd_rank=k,svd_s=perf_counter()-start,svd_bytes=k*8*n,
                               svd_ms=timed(lambda:left@(right@z[0])),
                               svd_clean=relative(((z@right.T)@left.T).numpy(),ref))
            if n<=1024 and row["distinct"]<n*n:
                unseen = ~reader.mask
                imputed = fit(torch.eye(n)).T.numpy()
                row.update(unseen_clean=relative(imputed[unseen],clean[unseen]),
                           unseen_noisy=relative(imputed[unseen],matrix[unseen]))
            print(n,seed,cap,noise,method,row.get("probes"),good,matched,
                  round(row["product_clean"],5),round(row["fit_s"],3),flush=True)
    return rows


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds",nargs="+",type=int,default=[35,58,81])
    parser.add_argument("--widths",nargs="+",type=int,default=[512,1024,4096])
    parser.add_argument("--estimate",action="store_true")
    parser.add_argument("--holdout",action="store_true",help="three further seeds at width 512 with pilot estimation")
    args = parser.parse_args()
    if args.holdout:
        args.widths,args.seeds,args.estimate = [512],[12,47,92],True
    torch.set_num_threads(1)
    for n in args.widths:
        rows = [r for seed in args.seeds for cap in ((4,1) if n==1024 else (4,)) for r in run(n,seed,cap,args.estimate)]
        kind = "holdout-" if args.holdout else ("estimate-" if args.estimate else "")
        Path(f"results/noisy-{kind}{n}.json").write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n")
