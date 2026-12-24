"""Verify integral cubic point equations and four independent classes modulo torsion."""
from ast import literal_eval
from math import isqrt
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent / "unit-tests"))
from heights import read


def mul(a, b):
    c = [0]*5
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            c[i+j] += u*v
    for j in (4,3):
        c[j-2] += 3*c[j]
        c[j-3] -= c[j]
    return c[:3]


def check(d, A, B, C, points):
    # x = d A/B, y = d C/B^2, in Z[t] with t^3 = 3t - 1.
    diff = [d*(u-v) for u,v in zip(mul(A,A),mul(B,B))]
    assert mul(C,C) == mul(mul(A,B),diff)
    assert any(B) and any(C)
    assert any(a*v != b*u for a,b in zip(A,B) for u,v in zip(A,B))
    for x,y in points:
        assert y*y == x**3-d*d*x
    basis = {}
    for p in range(7,2000,2):
        if p%9 not in (1,8) or d%p == 0 or any(p%i==0 for i in range(3,isqrt(p)+1,2)):
            continue
        if any(x.denominator%p==0 for x,_ in points):
            continue
        def reduce(a, t):
            return (a[0]+t*(a[1]+t*a[2]))%p
        def rational(x):
            return x.numerator*pow(x.denominator,-1,p)%p
        def cubic(t):
            return d*reduce(A,t)*pow(reduce(B,t),-1,p)%p
        roots = [i for i in range(p) if (i**3-3*i+1)%p==0]
        assert len(roots)==3
        if any(not reduce(B,i) for i in roots):
            continue
        for t in roots:
            xs = [rational(x) for x,_ in points]+[cubic(t),cubic((t*t-2)%p)]
            if any(x*(x-d)*(x+d)%p==0 for x in xs):
                continue
            for j in (0,1):
                vals = ([-1,d] if j==0 else [d,2*d])+[x+j*d for x in xs]
                r = sum((pow(v,(p-1)//2,p)==p-1)<<i for i,v in enumerate(vals))
                start = r
                while r:
                    k = r.bit_length()-1
                    if k not in basis:
                        basis[k] = r
                        print(p,t,j,format(start,"06b")[::-1])
                        break
                    r ^= basis[k]
                if len(basis)==6:
                    return
    raise AssertionError((d,basis))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    curves = [literal_eval(s) for s in (here/"points.txt").read_text().splitlines()]
    assert sorted(r[0] for r in curves)==[299,731,1073,1178]
    rational = {data[0]:pts for folder in ("unit-tests","quartic")
                for data,pts in read(here.parent/folder/"replay.txt")}
    for d,A,B,C in curves:
        print("d =",d)
        check(d,A,B,C,rational[d])
