"""Forward products from independent one-dimensional distance kernels."""
import json
from pathlib import Path
from time import perf_counter

import torch
from torch.nn import functional as F
from wittprobe.peel import peel
from examples.peel import timed


def convolution(first):
    """Apply a real symmetric Toeplitz kernel using a circulant embedding."""
    n = len(first)
    col = torch.cat((first,first.new_zeros(1),first[1:].flip(0)))
    spectrum = torch.fft.rfft(col)
    def apply(x):
        return torch.fft.irfft(torch.fft.rfft(x,n=2*n)*spectrum)[...,:n]
    return apply


@torch.no_grad()
def run(n,name,w,tol,seed):
    oracle = convolution(w)
    start = perf_counter()
    model = peel(oracle,n,leaf=32,symmetric=True,max_rank=32,
                 rtol=tol,seed=seed,verify=4)
    elapsed = perf_counter()-start
    x = torch.randn(16,n,dtype=w.dtype,generator=torch.Generator().manual_seed(9000+seed))
    target = oracle(x)
    error = (target-model(x)).norm(dim=1)/target.norm(dim=1)
    assert error.max()<50*tol
    row = dict(name=name,width=n,seed=seed,rtol=tol,
               params=sum(v.numel() for v in model.parameters()),
               bytes=sum(v.element_size()*v.numel() for v in model.state_dict().values()),
               elapsed_s=elapsed,max_ranks=[max(v) for v in model.ranks.values()],
               forward=model.report["forward"],max_error=float(error.max()),
               relative_error=float((target-model(x)).norm()/target.norm()),
               matvec_ms=timed(lambda:model(x[0])),fft_ms=timed(lambda:oracle(x[0])))
    if n==4096:
        # Only the small direct comparison forms a dense matrix. Build
        # it a few rows at a time to avoid another full size index tensor.
        dense = torch.empty(n,n,dtype=w.dtype)
        ids = torch.arange(n)
        for k in range(0,n,64):
            dense[k:k+64] = w[(ids[k:k+64,None]-ids[None,:]).abs()]
        direct = F.linear(x,dense)
        torch.testing.assert_close(target,direct,atol=1e-10,rtol=1e-10)
        row["dense_ms"] = timed(lambda:F.linear(x[0],dense))
    return row


if __name__=="__main__":
    torch.set_num_threads(1)
    rows = []
    for n in (4096,8192):
        d = torch.arange(n,dtype=torch.float64)
        kernels = {"inverse":1/(1+d)}
        if n>4096:
            kernels["gaussian"] = torch.exp(-(d/250).square())
            kernels["single"] = torch.exp(-d/32)
            kernels["triple"] = torch.exp(-d/2)+.5*torch.exp(-d/80)+.2*torch.exp(-d/500)
        for name,w in kernels.items():
            for tol in ([1e-9] if name in ("single","triple") else [1e-5,1e-9]):
                for seed in (35,58,81):
                    record = run(n,name,w,tol,seed)
                    print(n,name,tol,seed,record["forward"],record["max_error"],flush=True)
                    rows.append(record)
    Path("results/peel-kernels.json").write_text(json.dumps(rows,indent=2)+"\n")
