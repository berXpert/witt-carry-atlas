"""RR38. Recover two marked multiplication maps on each 66 or 70 minimum."""
from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
root = Path(__file__).resolve().parents[2]
ops = run_path(str(root/'rr28/ops.py'))
load, chart, filtration, insert, pack, mul, plus = (
    ops[k] for k in ('load','small_chart','filtration','insert','pack','multiply','plus'))
R = load(Path(sys.argv[1])/'45.txt',708)
O,E,M = ([p for p in R if chart(p)==t] for t in 'OEM')
layouts = (root/'rr29/review/shifted.txt').read_text().splitlines()
small = [[(E+M)[int(i)] for i in line.split()] for line in layouts]


def sites(sign,J,K,A,B,C,i):
    return frozenset(small[i]+[p for p in O if p[0]*p[26]%3==sign or (
        p[11]==J*p[0]%3 and p[17]==K*p[0]%3 and
        (p[20]==A*p[0]%3 or (p[20]==C*p[0]%3 and p[14]==B*p[0]%3)))])


def maps(W):
    # Work directly modulo ordinary child quadratics.
    cols = [pack(col) for col in zip(*reversed(W))]
    x,t,s,w = (cols[j] for j in (0,20,21,26))
    _, (C1,K1), (C2,_) = filtration(W,2)
    assert len(K1)==3 and all(not insert(K1.copy(),r) for r in (x,w,s))
    G = [mul(y,r) for y in (t,mul(t,t)) for r in (x,w,s)]
    assert all(insert(C1,g) for g in G)
    # Quotient coordinates via a fixed linear normal form.
    pivots = sorted(C2.items(),reverse=True)
    def reduce_col(u):
        for k,r in pivots:
            if (u[0]>>k)&1:
                u = plus(u,r[::-1])
            elif (u[1]>>k)&1:
                u = plus(u,r)
        return u


    unit = ((1<<len(W))-1,0)
    return [tuple(reduce_col(mul(g,col)) for g in G) for col in (x,s,w,cols[5],t,unit)]


def add(m,n):
    return tuple(plus(a,b) for a,b in zip(m,n))


def neg(m):
    return tuple(a[::-1] for a in m)


def rank(m):
    basis = {}
    for y in m:
        insert(basis,y)
    return len(basis)


def test(W):
    x,s,w,y,t,Z = maps(sorted(W))
    L = {((0,0),)*6}
    for v in (x,s,w):
        L.update([add(u,a) for u in L for a in (v,neg(v))])
    assert len(L)==27

    # The first pair and fixed grid values distinguish one linear form.
    u, = [v for v in (x,s,neg(add(x,s))) if rank(add(Z,v))==3]

    # Rank-one elements of the two multiplication-map fibers.
    by = [add(y,a) for a in L if rank(add(y,a))==1]
    bt = [add(t,a) for a in L if rank(add(t,a))==1]
    assert len(by)==4 and add(add(*by[:2]),add(*by[2:]))==y
    assert bt==[add(t,neg(u))]
    return rank(add(y,t))


seen,counts = set(),Counter()
for sign in (1,2):
    for J,K,A,B,C,i in product(range(3),repeat=6):
        if A==C or A*C:
            continue
        W = sites(sign,J,K,A,B,C,i)
        assert len(W)==184 and W not in seen
        seen.add(W)
        n = sum(not p[20] for p in W)
        slope = sign*(A+C)%3
        r = test(W)
        assert r==slope+1
        counts[n,slope,r]+=1
assert len(seen)==648 and len(counts)==4
for (n,slope,r),count in sorted(counts.items()):
    assert count==162
    print(n,'signed slope',slope,'marked rank',r,'minima',count)
