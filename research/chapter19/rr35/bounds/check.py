"""RR35: normalize full raw supports and the six degree-one readings."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
from runpy import run_path
import csv
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
root = Path(__file__).resolve().parents[2]
ops = run_path(str(root/'rr28/ops.py'))
rows = ops['load'](Path(sys.argv[1])/'45.txt',708)
O,E,M = ([p for p in rows if ops['small_chart'](p)==k] for k in 'OEM')
small = [[(E+M)[int(n)] for n in line.split()]
         for line in (root/'rr29/review/shifted.txt').read_text().splitlines()]


@lru_cache(None)
def sites(sig,J,K,A,B,C,i):
    chosen = set(small[i])
    for p in O:
        x = p[0]
        if x*p[26]%3==sig or (x*p[11]%3==J and x*p[17]%3==K and
                              (x*p[20]%3==A or (x*p[20]%3==C and x*p[14]%3==B))):
            chosen.add(p)
    assert len(chosen)==184
    return frozenset(p+(1,) for p in chosen)


def change(p,sig,J,K,B,i,u):
    # 21 U, 21 V, then Z. Preserve independent coordinates off the support.
    z = list(p)
    o,e = -p[8],-p[21]-p[0]
    d = (u-1)*e
    for k in (0,2,4,21,24,25):
        z[k] += d
    z[22] -= d
    for k in (5,26):
        z[k] *= sig
    for k,a in ((11,J),(17,K)):
        z[k] -= a*o
        z[k+21] += a*o
    z[14] = u*(p[14]-B*o+i*e)
    z[35] = u*(p[35]+p[14]+o-i*e)-o-z[14]
    z[20] = u*p[20]
    z[41] += p[20]-z[20]
    return tuple(a%3 for a in z)


def readings(p,sig):
    x,t,s,w = p[0],p[20],p[21],p[26]
    return tuple(t**j*y%3 for j in (1,2) for y in (x,-s-x,w-sig*x))


def pull(g,sig,u):
    out = []
    for j,(a,b,c) in enumerate((g[:3],g[3:]),1):
        out.extend((u**j*y)%3 for y in (a+(u-1)*b,u*b,sig*c-(u-1)*b))
    return tuple(out)


axes = [tuple(int(k==j) for k in range(43)) for j in range(43)]
for sig,u in product((1,2),repeat=2):
    assert len({pull(g,sig,u) for g in product(range(3),repeat=6)})==3**6
canonical = {64:(1,2),66:(1,0),70:(0,1)}
counts,classes,seen = Counter(),defaultdict(set),set()
with (root/'rr33/catalog.csv').open() as f:
    for row in csv.DictReader(f):
        if row['case']!='45':
            continue
        sig,J,K,A,B,C,i = (int(row[k]) for k in ('sign','J','K','A','B','C','small'))
        n = int(row['size'])
        u = A or C
        assert u in (1,2) and (u*A%3,u*C%3)==canonical[n]
        forward = sig,J,K,B,i,u
        inverse = sig,-J,-K,-u*B,-i,u
        assert all(change(change(p,*forward),*inverse)==p for p in axes)
        source = sites(sig,J,K,A,B,C,i)
        assert source not in seen and sum(p[20]==0 for p in source)==n
        seen.add(source)
        target = set()
        for p in source:
            z = change(p,*forward)
            assert readings(z,1)==pull(readings(p,sig),sig,u)
            target.add(z)
        a,c = canonical[n]
        assert target==sites(1,0,0,a,0,c,0)
        counts[n]+=1
        classes[n].add(int(row['table']))
assert len(seen)==972
for n,fixed in ((64,54),(66,108),(70,324)):
    assert counts[n]==324 and len(classes[n])==fixed
    print(n,'minima',counts[n],'fixed tables',fixed,'normalized slopes',*canonical[n])
