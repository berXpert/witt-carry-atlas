"""RR35. Check a slope flip and projective multiplication ranks."""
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


def flip(p):
    q = list(p)
    # x'=-s, s'=-x. Apply the same increments to the repeated entries.
    u = -p[0]-p[21]
    for j in (0,2,4,21,24,25):
        q[j] += u
    q[22] -= u
    for j in (14,20,35,41):
        q[j] = -p[j]
    q[35] -= p[8]
    return tuple(j%3 for j in q)


def sites(sign,J,K,A,B,C,i):
    return frozenset(small[i]+[p for p in O if p[0]*p[26]%3==sign or (
        p[11]==J*p[0]%3 and p[17]==K*p[0]%3 and
        (p[20]==A*p[0]%3 or (p[20]==C*p[0]%3 and p[14]==B*p[0]%3)))])


def histogram(W):
    # Work directly modulo ordinary child quadratics.
    cols = [pack(col) for col in zip(*reversed(W))]
    linear = {len(W)-1:((1<<len(W))-1,0)}
    for col in cols:
        insert(linear,col)
    x,t,s,w = (cols[j] for j in (0,20,21,26))
    _, (C1,K1), (C2,_) = filtration(W,2)
    assert all(not insert(K1,r) for r in (x,w,s))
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

    maps = [[reduce_col(mul(g,col)) for col in linear.values()] for g in G]
    counts = Counter()
    for i,g in enumerate(maps):
        for a in product(range(3),repeat=i):
            y = g
            for j,z in enumerate(a):
                if z:
                    y = [plus(u,v if z==1 else v[::-1]) for u,v in zip(y,maps[j])]
            B = {}
            for col in y:
                insert(B,col)
            counts[len(B)] += 1
    assert sum(counts.values())==364
    return tuple(sorted(counts.items()))


for j in range(42):
    p = tuple(int(k==j) for k in range(42))
    assert flip(flip(p))==p
image = {p:flip(p) for p in O+E+M}
counts = Counter()
seen = set()
for sign in (1,2):
    for J,K,A,B,C,i in product(range(3),repeat=6):
        if A==C:
            continue
        W = sites(sign,J,K,A,B,C,i)
        assert len(W)==184 and W not in seen
        seen.add(W)
        assert frozenset(image[p] for p in W)==sites(sign,J,K,-A,-B,-C,i)
        n = sum(not p[20] for p in W)
        counts[n,histogram(sorted(W))] += 1
assert len(counts)==3
for (n,h),c in sorted(counts.items()):
    assert c==324 and dict(h)[3]=={64:6,66:12,70:27}[n]
    print(n,'flips',c,'projective ranks',h)
