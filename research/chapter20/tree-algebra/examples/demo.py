"""A shuffled hidden operator, a direct solve, a product and two diagonals."""
import argparse
import torch
from wittalgebra import snapshot,factorize,block_product,inverse_diagonal,compress
from examples.compiled import pair
from examples.wide import rel,norm_bound


@torch.no_grad()
def demo(n):
    a,b,ma,mb,times,probes = pair(n,35,torch.float32)
    p,q = snapshot(ma),snapshot(mb)
    print(f"Recovered two {n:,}-wide trees in {sum(times):.3f} s using {probes} forward products")
    assert norm_bound(p)<16
    f = factorize(p,shift=16)
    rhs = torch.randn(n,generator=torch.Generator().manual_seed(25))
    x = f.solve(rhs).double()
    residual = rel(a(x)+16*x,rhs.double())
    print(f"Solver {f.nbytes/2**20:.3f} MiB, original relative residual {residual:.3g}")
    print(f"Signed log determinant {f.slogdet()}")
    product = block_product(p,q)
    expected = a(b(rhs.double()))
    err = rel(product(rhs).double(),expected)
    print(f"Product {product.nbytes/2**20:.3f} MiB, relative error {err:.3g}")
    d = product.diagonal()
    di = inverse_diagonal(f)
    print("First three product diagonal entries",d[:3].tolist())
    print("First three inverse diagonal entries",di[:3].tolist())
    assert max(err,residual)<1e-5
    if n<=65536:
        small,report = compress(product.as_tree(),max_rank=4)
        print(f"Rank cap 4 uses {small.nbytes/2**20:.3f} MiB, predicted relative Frobenius loss {report.relative_error:.3g}")


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--width",type=int,default=4096)
    args = cli.parse_args()
    torch.set_num_threads(1)
    demo(args.width)
