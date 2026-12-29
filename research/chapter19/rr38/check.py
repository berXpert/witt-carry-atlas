"""RR38. A joint rank invariant from three prescribed grid readings."""
from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
root = Path(__file__).resolve().parents[1]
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


def actions(W):
    # Work directly modulo ordinary child quadratics.
    cols = [pack(col) for col in zip(*reversed(W))]
    x,t,s,w = (cols[j] for j in (0,20,21,26))
    _, (C1,K1), (C2,_) = filtration(W,2)
    assert len(K1)==3
    labels = {}
    for r in (x,w,s):
        assert insert(labels,r) and not insert(K1,r)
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

    return [[reduce_col(mul(g,col)) for g in G] for col in (x,s,w,cols[5],t,((1<<len(W))-1,0))]

def rank(m,v):
    basis = {}
    for j in range(6):
        a = (0,0)
        for y,k in zip(m,v):
            if k%3:
                a = plus(a,y[j] if k%3==1 else y[j][::-1])
        insert(basis,a)
    return len(basis)


def test(W):
    m = actions(W)
    # X is confined to the first paired prefix. T and Y may use any
    # grid equation, whose restrictions span the three labels x,s,w.
    X = [(a,1-a,0,0,0,0) for a in range(3) if rank(m,(a,1-a,0,0,0,1))==3]
    T = [v+(0,1,0) for v in product(range(3),repeat=3) if rank(m,v+(0,1,0))==1]
    Y = [v+(1,0,0) for v in product(range(3),repeat=3) if rank(m,v+(1,0,0))==2]
    hits = sum(rank(m,tuple(a+b+c for a,b,c in zip(x,t,y)))==2 for x,t,y in product(X,T,Y))
    return len(X),len(T),len(Y),hits


counts = Counter()
seen = set()
for sign in (1,2):
    for J,K,A,B,C,i in product(range(3),repeat=6):
        if A==C:
            continue
        W = sites(sign,J,K,A,B,C,i)
        assert len(W)==184 and W not in seen
        seen.add(W)
        size = sum(not p[20] for p in W)
        key = sign*(A+C)%3
        counts[size,key,test(sorted(W))] += 1
assert len(seen)==972
for (size,key,result),n in sorted(counts.items()):
    print(size,'sign',key,'X T Y hits',*result,'count',n)
