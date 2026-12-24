"""Layer calculations on the four Hesse examples, including exact old symbols."""
from pathlib import Path
import sys

base = Path(__file__).resolve().parent
sys.path.insert(0, str(base.parent / "atlas"))
from audit import path, solve, kernel


def order(row):
    # Lucas: the transform Y -> 1+T modulo 3 is a product over trit positions.
    v = row.copy()
    step = 1
    while step < len(v):
        for i in range(0,len(v),3*step):
            for j in range(i,i+step):
                a,b,c = v[j],v[j+step],v[j+2*step]
                v[j],v[j+step],v[j+2*step] = (a+b+c)%3,(b-c)%3,c%3
        step *= 3
    assert step == len(v)
    return next(i for i,z in enumerate(v) if z%3)


def check(d, factors, n, table):
    m = 3**n
    b = sum(2*3**(i-1) for i in range(n-1,0,-2))
    assert b == (m-2+(-1)**n)//4
    D,weights = kernel(d) if d>1 else (1,[(0,1)])
    # The period and pairing factors suppressed here are 3-units.
    v = [sum(s*sum(table[i] for i in path(a*D+3*m*u,3*m*D)) for u,s in weights)
         for a in (pow(4,j,3*m) for j in range(m))]
    k = (2 if n%2 else 4) if d==34 else 0
    assert order(v)==b+k
    longest = total = 0
    for p,eps in factors:
        h = next(j for j in range(m) if pow(4,j,3*m) in (p%(3*m),(-p)%(3*m)))
        v = [x-eps*v[(j+h)%m] for j,x in enumerate(v)]
        g = 1
        while (p*p-1)%(9*g)==0:
            g *= 3
        if eps==1:
            assert h%g==0 and h%(3*g)
            total += g
            longest = max(longest,g)
        assert order(v)==b+k+total
    assert order(v)<m-1 and order([z+1 for z in v])==order(v)
    assert m//3 >= k+max(b,longest)
    print("d, n, b, old degree, shift, raw order, signed degree",d,n,b,k,total,order(v),order(v)-b)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    table = solve()
    for d,factors,start in [
        (1, [(11,-1),(47,1),(384913,1)],7),
        (1, [(11,1),(59,1),(239,1),(12637,1)],5),
        (1, [(11,1),(37,-1)],1),
        (34,[(61,1),(193,1),(863,1)],4),
    ]:
        for n in (start,start+1):
            check(d,factors,n,table)
