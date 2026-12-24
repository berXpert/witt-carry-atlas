"""Exact cubic carry on the canonical quotient, including the linear correction."""
import json
from fractions import Fraction as Q

from sample import inputs
from layers import kernel, path, solve, divide, moment, recover
from astra.carry import residue


def check(d, table):
    D, weights = kernel(d)
    scale = 2 if d==D else 4
    def symbol(a,b):
        return sum(sign*sum(table[i] for i in path(a*D+b*u,b*D)) for u,sign in weights)
    assert symbol(0,1)==0
    out = [d]
    for n in (3,4):
        m = 3**(n+1)
        row = [symbol(pow(4,j,m),m) for j in range(3**n)]
        conductor = (32 if d%2 else 16)*d*d
        k = next(i for i in range(len(row)) if conductor*pow(4,i,m)%m in (1,m-1))
        assert all(w == -row[(k-j)%len(row)] for j,w in enumerate(row))
        for j in range(n-1,0,-2):
            row = divide(row,j)
        row = [(-1)**(1+n//2)*z for z in row]
        C = [Q(moment(row,i),scale) for i in range(4)]
        assert C[0] == 0 and not any(residue(x,9) for x in C[1:3])
        value = recover(range(n,0,-2),3,C)
        assert value == residue(C[3] - (C[1]/3 if n==3 else 0),9)
        first = next(i for i in range(len(row)-1) if moment(row,i)%3)
        assert first >= 3 and (first==3)==(value%3!=0)
        out.append([first, residue(C[1],27),residue(C[2],9),residue(C[3],9),value])
    return out


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    table = solve()
    for d,_ in inputs():
        print(json.dumps(check(d,table)),flush=True)
