"""Both labels and ranks hidden. Only forward matrix-vector products."""
from dataclasses import asdict
import argparse
import json
from pathlib import Path
from time import perf_counter

import numpy as np
import torch
from witttree import TreeProjection,levels
from witthier.sketch import OrderedTree

from wittprobe.blind import blind_symmetric
from examples.products import median_ms


@torch.no_grad()
def trial(n,s,r=4):
    torch.manual_seed(s)
    rng = np.random.default_rng(1000+s)
    g = n//8
    hs = levels(g)
    p = TreeProjection(n,n,g,{h:r for h in hs}).double()
    p.blocks.copy_((p.blocks+p.blocks.transpose(-1,-2))*.5)
    actual = {}
    for j,h in enumerate(hs):
        edge = p.edges[str(h)]
        ranks = rng.integers(1,r+1,h//2).repeat(2)
        if j<3:
            ranks[:] = min(j+2,r)
        actual[h] = ranks
        edge.down.normal_(std=(r*len(hs)*n/h)**-.25)
        edge.down.mul_(torch.from_numpy(np.arange(r)[None,:]<ranks[:,None])[:,:,None])
        edge.up[:,0].copy_(edge.down.transpose(1,2))
    labels = rng.permutation(n)
    original = OrderedTree(p,np.argsort(labels))
    calls = []
    def apply(x):
        calls.append(len(x))
        return original(x)
    start = perf_counter()
    m,report = blind_symmetric(apply,n,max_rank=r,seed=s+2000)
    compact = m.compact()
    sec = perf_counter()-start
    assert sum(calls)==report.forward
    detected = labels[m.order.numpy()]
    for h in hs:
        idx = detected.reshape(h,-1)//(n//h)
        assert np.all(idx==idx[:,0:1])
        assert np.array_equal(m.inferred[h],actual[h][idx[:,0]])
    x = torch.randn(5,n,generator=torch.Generator().manual_seed(s+3000))
    y = original(x.double())
    err = (compact(x).double()-y).norm(dim=1)/y.norm(dim=1)
    assert err.max()<1e-5
    size = sum(t.numel()*t.element_size() for t in compact.state_dict().values())
    ms = median_ms(lambda:compact(x[:1]))
    print(n,s,report.forward,sec,ms,float(err.max()),size,flush=True)
    return dict(n=n,seed=s,cap=r,products=report.forward,seconds=sec,
                max_err=float(err.max()),matvec_ms=ms,compact_bytes=size,
                rank_counts=np.bincount(np.concatenate(list(actual.values()))).tolist(),
                calls=calls,nodes=sum(hs),**asdict(report))


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--widths",type=int,nargs="+",default=[512,4096,16384,65536])
    cli.add_argument("--seeds",type=int,nargs="+",default=[35,58,81])
    args = cli.parse_args()
    torch.set_num_threads(1)
    for n in args.widths:
        rows = [trial(n,s) for s in args.seeds]
        Path(f"results/blind-{n}.json").write_text(json.dumps(rows,indent=2)+"\n")
