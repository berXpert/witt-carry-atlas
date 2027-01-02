"""Matched single-thread small dense controls. Dense storage is restricted to n<=4096."""
import argparse
import json
from pathlib import Path
from statistics import median
from time import perf_counter

import numpy as np
import scipy
import scipy.linalg as la
from threadpoolctl import threadpool_limits, threadpool_info
import torch

from examples.compiled import pair
from examples.wide import norm_bound, rel, rss
from wittalgebra import block_product, snapshot, compose, multiply, factorize, inverse


def measure(fn,count):
    fn()
    values = []
    for _ in range(count):
        t = perf_counter()
        fn()
        values.append((perf_counter()-t)*1000)
    return dict(ms=median(values),samples=values)


@torch.no_grad()
def trial(n,seed):
    if n>4096:
        raise ValueError("dense control capped at 4,096")
    a,b,ma,mb,discovery,counts = pair(n,seed,torch.float64)
    p,q = snapshot(ma),snapshot(mb)
    assert norm_bound(p)<16
    ab = multiply(p,q)
    local = block_product(p,q)
    ab_lazy = compose(p,q)
    f = factorize(p,shift=16)
    inv = inverse(f)
    # Materialize references only for this control, one row panel at a time.
    def dense(op):
        out = torch.empty(n,n,dtype=torch.double)
        for j in range(0,n,64):
            size = min(64,n-j)
            x = torch.zeros(size,n,dtype=torch.double)
            x[:,j:j+size] = torch.eye(size)
            out[j:j+64] = op(x)
        return out.T.contiguous()
    A,B = dense(a),dense(b)
    D = A+16*torch.eye(n,dtype=A.dtype)
    x = torch.randn(n,dtype=A.dtype,generator=torch.Generator().manual_seed(35))
    y,z = A@(B@x),torch.linalg.solve(D,x)
    chol = torch.linalg.cholesky(D)
    def torch_solve():
        return torch.cholesky_solve(x[:,None],chol)[:,0]
    d = np.asfortranarray(D.numpy())
    xx = x.numpy()
    ch = la.cholesky(d,lower=True,check_finite=False)
    def scipy_solve():
        tmp = la.solve_triangular(ch,xx,lower=True,check_finite=False)
        return la.solve_triangular(ch,tmp,lower=True,trans="T",check_finite=False)
    errors = {"compiled":rel(ab(x),y),"compose":rel(ab_lazy(x),y),
              "solve":rel(f(x),z),"inverse":rel(inv(x),z),
              "torch":rel(torch_solve(),z),"scipy":rel(torch.from_numpy(scipy_solve()),z)}
    def diagonal():
        return np.einsum("ij,ji->i",A.numpy(),B.numpy())
    errors["local"] = rel(local(x),y)
    errors["diagonal"] = rel(local.diagonal(),torch.from_numpy(diagonal()))
    assert max(errors.values())<1e-7
    check = torch.linalg.slogdet(D)
    assert f.sign==check.sign and abs(f.logabsdet-float(check.logabsdet))<1e-5
    hot = dict(local_mv=lambda:local(x),local_diag=local.diagonal,numpy_diag=diagonal,
               prior_mv=lambda:ma(x),torch_mv=lambda:A@x,numpy_mv=lambda:A.numpy()@xx,
               prior_chain=lambda:ma(mb(x)),torch_chain=lambda:A@(B@x),
               numpy_chain=lambda:A.numpy()@(B.numpy()@xx),
               lazy=lambda:ab_lazy(x),compiled=lambda:ab(x),
               solve=lambda:f.solve(x),inverse=lambda:inv(x),
               scipy_reuse=scipy_solve,torch_reuse=torch_solve)
    cold = dict(build_local=lambda:block_product(p,q),
                build_product=lambda:multiply(p,q),numpy_product=lambda:A.numpy()@B.numpy(),
                torch_product=lambda:A@B,build_solver=lambda:factorize(p,shift=16),
                build_inverse=lambda:inverse(f),numpy_solve=lambda:np.linalg.solve(d,xx),
                scipy_cholesky=lambda:la.cholesky(d,lower=True,check_finite=False),
                torch_cholesky=lambda:torch.linalg.cholesky(D),
                torch_solve=lambda:torch.linalg.solve(D,x))
    record = {k:measure(fn,9) for k,fn in hot.items()}
    for k,fn in cold.items():
        record[k] = measure(fn,3)
        print(n,k,round(record[k]["ms"],3),flush=True)
    return dict(n=n,seed=seed,precision="float64",discovery=discovery,probes=counts,
                errors=errors,record=record,solver_bytes=f.nbytes,product_bytes=ab.nbytes,
                dense_bytes=8*n*n,peak_mib=rss(),
                libraries=[{k:v for k,v in info.items() if k!="filepath"} for info in threadpool_info()],
                versions=[np.__version__,scipy.__version__,str(torch.__version__)])


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--widths",nargs="+",type=int,default=[256,1024,2048,4096])
    args = cli.parse_args()
    torch.set_num_threads(1)
    with threadpool_limits(limits=1):
        for n in args.widths:
            data = trial(n,35)
            Path(f"results/dense-{n}.json").write_text(json.dumps(data,indent=2)+"\n")
