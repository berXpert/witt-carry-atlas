"""Exact Fourier twist rows for leading residues mod 9 and first unit degrees."""
import sys
from fractions import Fraction as Q
from points import cyclo, signed, inputs

sys.path[:0] = [str(signed/"atlas"), str(cyclo)]
from audit import kernel, path, solve
from vela.symbols import divide, moment
from astra.carry import recover


def layers(d,r,table):
    D,weights = kernel(d) if d != 1 else (1,[(0,1)])
    scale = 2 if D==d else 4

    def symbol(a,b):
        return sum(sign*sum(table[i] for i in path(a*D+b*u,b*D)) for u,sign in weights)

    central = symbol(0,1)
    assert (central == 0) == (r > 0)
    out = [d, str(Q(central,2*scale))]
    for n in (3,4):
        m = 3**(n+1)
        row = [symbol(pow(4,j,m),m) for j in range(3**n)]
        cond = (32 if d%2 else 16)*d*d
        k = next(i for i in range(len(row)) if cond*pow(4,i,m)%m in (1,m-1))
        assert all(w == (-1)**r*row[(k-j)%len(row)] for j,w in enumerate(row))
        for j in range(n-1,0,-2):
            row = divide(row,j)
        row = [(-1)**(1+n//2)*z for z in row]
        assert sum(row) == central
        levels = range(n,0,-2)
        value = recover(levels,r,[Q(moment(row,j),scale) for j in range(r+1)])
        h = next(i for i in range(len(row)-1) if moment(row,i)%3)
        assert h >= r and (h==r) == (value%3!=0)
        out.append([h,value])
    return out


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    import json
    table = solve()
    for d,(_,pts) in inputs().items():
        print(json.dumps(layers(d,len(pts),table)),flush=True)
