"""Profile Metal, PyTorch MPS dense linear and eager sibling projections."""
from statistics import median
from time import perf_counter_ns

import torch
from torch.nn import functional as F

from witttree.metal import pack
from witttree.projection import TreeProjection


def timed(f, calls=1):
    torch.mps.synchronize()
    start = perf_counter_ns()
    for _ in range(calls):
        f()
    torch.mps.synchronize()
    return (perf_counter_ns()-start)/calls/1e6


def compare(paths, calls):
    values = [[] for _ in paths]
    for trial in range(9):
        for j in range(len(paths)):
            k = (j+trial)%len(paths)
            values[k].append(timed(paths[k],calls))
    return list(map(median,values))


@torch.no_grad()
def run():
    torch.set_num_threads(1)
    print("PyTorch",torch.__version__,"float32, single CPU thread, MPS")
    print("width tokens max_abs_error warm_ms[dense,eager,packed,(padded)] "
          "synchronized_ms[dense,eager,packed,(padded)]")
    for d in (96,768,1024):
        torch.manual_seed(35)
        r = d//12
        proj = TreeProjection(d,d,4,{2:r,4:r},parts=3)
        for edge in proj.edges.values():
            edge.up.uniform_(-r**-.5,r**-.5)
        dense = proj.matrix().to("mps")
        packed = []
        for pad in ([False,True] if r%8 else [False]):
            torch.mps.synchronize()
            start = perf_counter_ns()
            packed.append(pack(proj,pad_ranks=pad))
            torch.mps.synchronize()
            print(f"# width {d}, pad {pad}, pack from CPU ms {(perf_counter_ns()-start)/1e6:.5f}, "
                  f"dense values {dense.numel()}, packed values "
                  f"{sum(t.numel() for t in packed[-1].buffers())}")
        eager = proj.to("mps")
        for n in (1,32):
            x = torch.randn(n,d).to("mps")
            paths = [lambda: F.linear(x,dense),lambda: eager(x)]
            paths.extend(lambda op=op: op(x) for op in packed)
            # Includes compilation for new signatures, subject to driver caching.
            print("# packed first call ms",*(f"{timed(f):.5f}" for f in paths[2:]))
            reference = paths[0]()
            results = [f() for f in paths[1:]]
            for value in results:
                torch.testing.assert_close(value.cpu(),reference.cpu(),atol=1e-4,rtol=1e-4)
            error = max((value-reference).abs().max().item() for value in results)
            for f in paths:
                timed(f,8)
            print(d,n,f"{error:.3g}",*(f"{x:.6f}" for x in compare(paths,64)+compare(paths,1)),
                  flush=True)


if __name__=="__main__":
    run()
