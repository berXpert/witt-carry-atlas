"""Matrix-free matvec and an independent double-precision row check."""
import json
from pathlib import Path
from statistics import median
from time import perf_counter_ns

import torch
from torch.nn import functional as F

from witttree import TreeProjection, levels


def row(proj,x,t):
    # Build only a single row. Every coefficient belongs to either the
    # diagonal leaf or exactly one ancestor's opposite child.
    d = x.numel()
    w = torch.empty(d,dtype=torch.float64)
    leaf,offset = divmod(t,proj.bo)
    j = leaf*proj.bi
    w[j:j+proj.bi] = proj.blocks[leaf,0,offset]
    for h in levels(proj.g):
        edge = proj.edges[str(h)]
        b = d//h
        c,offset = divmod(t,b)
        j = (c^1)*b
        w[j:j+b] = edge.up[c,0,offset].double() @ edge.down[c^1].double()
    return w @ x.double()


def timing(f):
    f()
    ms = []
    for _ in range(9):
        t = perf_counter_ns()
        f()
        ms.append((perf_counter_ns()-t)/1e6)
    return median(ms)


@torch.no_grad()
def run(d):
    torch.manual_seed(35)
    groups = d//8
    p = TreeProjection(d,d,groups,{h:1 for h in levels(groups)})
    for edge in p.edges.values():
        edge.up.normal_(std=len(p.edges)**-.5)
    x = torch.randn(d)
    y = p(x)
    assert torch.isfinite(y).all()
    rows = [0,7,8,d//2-1,d//2,d-1]+torch.randint(d,(26,)).tolist()
    expected = torch.stack([row(p,x,t) for t in rows])
    error = (expected-y[rows]).abs().max().item()
    torch.testing.assert_close(expected,y[rows].double(),rtol=2e-5,atol=2e-5)
    count = sum(v.numel() for v in p.parameters())
    assert count==d*(8+2*len(p.edges))
    result = dict(d=d,levels=len(p.edges),params=count,coefficient_bytes=4*count,
                  dense_bytes=4*d*d,tree_ms=timing(lambda:p(x)),sample_rows=rows,
                  max_abs_error=error)
    if d<=4096:
        w = p.matrix()
        torch.testing.assert_close(y,F.linear(x,w),rtol=2e-5,atol=2e-5)
        result["dense_ms"] = timing(lambda:F.linear(x,w))
    print(d,count,result["tree_ms"],result.get("dense_ms"),error)
    return result


if __name__=="__main__":
    torch.set_num_threads(1)
    rows = [run(2**e) for e in (12,16,20)]
    Path("results/large.json").write_text(json.dumps(rows,indent=2)+"\n")
