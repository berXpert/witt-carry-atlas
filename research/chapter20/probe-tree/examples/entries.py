"""Blind mixed-rank recovery from an implicit matrix exposing entries only."""
import argparse
import json
from pathlib import Path
import resource
from statistics import median
import sys
from time import perf_counter

import numpy as np
import torch
from witttree import TreeProjection,TreeSVD,levels

from wittprobe.entries import fit_ranked


class Reader:
    """Synthesize each scalar from the label's first diverging bit."""
    def __init__(self,model,labels):
        self.labels = labels
        self.b = model.bi
        hs = levels(model.g)
        n,r = model.i,max(model.ranks.values())
        self.diag = model.blocks[:,0].numpy()
        self.u = np.zeros((len(hs),n,r),dtype=self.diag.dtype)
        self.v = np.zeros_like(self.u)
        for j,h in enumerate(reversed(hs)):
            e = model.edges[str(h)]
            k = model.ranks[h]
            self.u[j,:,:k] = e.up.numpy().reshape(n,k)
            self.v[j,:,:k] = e.down.numpy().transpose(0,2,1).reshape(n,k)
        self.seen = np.zeros((n,n),bool) if n<=1024 else None
        self.calls = 0

    def __call__(self,rows,cols):
        i,j = np.broadcast_arrays(self.labels[rows],self.labels[cols])
        self.calls += i.size
        if self.seen is not None:
            self.seen[rows,cols] = True
        level = np.frexp((i//self.b)^(j//self.b))[1]-1
        y = (self.u[level,i]*self.v[level,j]).sum(-1)
        mask = level<0
        a,b = i[mask],j[mask]
        y[mask] = self.diag[a//self.b,a%self.b,b%self.b]
        return y


def timing(fn):
    fn()
    times = []
    for _ in range(9):
        t = perf_counter()
        fn()
        times.append((perf_counter()-t)*1e3)
    return median(times)


@torch.no_grad()
def run(width,seed,kind,leaf=8,cap=4,known=False):
    torch.manual_seed(seed)
    n,g = width,width//leaf
    hs = levels(g)
    rng = np.random.default_rng(seed+1000)
    ranks = {h:(cap if kind=="mixed" else int(kind)) for h in hs}
    source = TreeProjection(n,n,g,ranks)
    directed = {}
    for j,h in enumerate(hs):
        e = source.edges[str(h)]
        e.up.normal_(std=1./(ranks[h]*len(hs))**.5)
        rr = (rng.integers(1,cap+1,h) if kind=="mixed" else np.full(h,ranks[h]))
        if kind=="mixed" and j<3:
            rr[:] = [2,3,4][j]
        directed[h] = rr
        e.up.mul_(torch.from_numpy(np.arange(ranks[h])[None,:]<rr[:,None])[:,None,None,:])
    labels = rng.permutation(n)
    reader = Reader(source,labels)
    order = np.argsort(labels) if known else None
    start = perf_counter()
    result = fit_ranked(reader,n,leaf,max_rank=cap,order=order,seed=seed+2000)
    elapsed = perf_counter()-start
    assert result.requests==reader.calls
    recovered = labels[result.order.numpy()]
    for h in hs:
        real = recovered.reshape(h,-1)//(n//h)
        assert (real==real[:,:1]).all()
        assert np.array_equal(result.inferred[h],directed[h][real[:,0]])
    total = sum(p.numel() for p in result.parameters())
    assert total==n*(leaf+2*sum(result.projection.ranks.values()))
    x = torch.randn((5,n),generator=torch.Generator().manual_seed(seed+3000))
    inv = torch.from_numpy(np.argsort(labels))
    def truth(x):
        return source(x.index_select(-1,inv)).index_select(-1,torch.from_numpy(labels))
    ref = truth(x)
    error = (result(x)-ref).norm(dim=-1)/ref.norm(dim=-1)
    assert error.max()<5e-5
    row = dict(width=n,seed=seed,kind=kind,known=known,cap=cap,leaf=leaf,
               requests=result.requests,request_fraction=result.requests/(n*n),
               directed_counts=np.bincount(np.concatenate(list(directed.values()))).tolist(),
               matched_groups=sum(hs),matched_ranks=sum(hs),
               max_ranks=result.projection.ranks,
               panels=sum(int(a.sum()) for a in result.attempts.values()),
               max_panels=max(int(a.max()) for a in result.attempts.values()),
               fit_s=elapsed,held_out_rel_l2=error.tolist(),
               coefficient_bytes=4*total,index_bytes=n*8,dense_bytes=n*n*4,
               ordered_ms=timing(lambda:source(x[0])),recovered_ms=timing(lambda:result(x[0])))
    compact = result.compact()
    y = compact(x)
    torch.testing.assert_close(y,result(x),atol=1e-5,rtol=1e-5)
    row["compact_ms"] = timing(lambda:compact(x[0]))
    row["compact_bytes"] = sum(t.numel()*t.element_size() for t in compact.state_dict().values())
    row["compact_max_relative"] = float(((y-ref).norm(dim=-1)/ref.norm(dim=-1)).max())
    del compact
    if n<=1024:
        w = source.matrix()[labels][:,labels]
        unseen = torch.from_numpy(~reader.seen)
        row["unseen"] = int(unseen.sum())
        y = result(torch.eye(n)).T
        assert row["unseen"]
        row["unseen_error"] = float((w-y)[unseen].norm()/w[unseen].norm())
        row["matrix_error"] = float((w-y).norm()/w.norm())
        a = np.arange(n)
        torch.testing.assert_close(torch.from_numpy(reader(a[:,None],a[None,:])),w)
        # The previous weight fitter sees the full matrix in its shuffled order.
        row["wrong_order_error"] = TreeSVD(w,g).relative_error(sum(result.projection.ranks.values()))
        row["dense_ms"] = timing(lambda:w@x[0])
        if kind=="mixed" and not known:
            for name,op in (("underspecified",w),("iid",torch.randn_like(w)),
                            ("noisy",w+.001*w.square().mean().sqrt()*torch.randn_like(w))):
                try:
                    fit_ranked(lambda i,j:op.numpy()[i,j],n,leaf,seed=seed+2000,
                               max_rank=cap-1 if name=="underspecified" else cap)
                    row[name+"_rejected"] = False
                except ValueError:
                    row[name+"_rejected"] = True
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    row["process_peak_bytes"] = int(rss if sys.platform=="darwin" else rss*1024)
    print(n,seed,kind,known,round(elapsed,4),result.requests,round(row["request_fraction"],5),
          float(error.max()),round(row["recovered_ms"],4),row["process_peak_bytes"]//2**20,flush=True)
    return row


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",type=int,nargs="+",default=[35,58,81])
    cli.add_argument("--sizes",type=int,nargs="+",default=[512,4096,131072])
    args = cli.parse_args()
    torch.set_num_threads(1)
    data = []
    for n in args.sizes:
        for seed in args.seeds:
            if n<=512:
                for rank in (2,3,4,6):
                    data.append(run(n,seed,rank,cap=max(rank,4)))
                data.append(run(n,seed,12,leaf=16,cap=12,known=True))
            data.append(run(n,seed,"mixed"))
    Path("results/entries.json").write_text(json.dumps(data,indent=2)+"\n")
