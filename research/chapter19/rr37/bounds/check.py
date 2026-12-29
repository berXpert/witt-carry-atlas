"""RR37: pointwise grid changes on actual site sets."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
root = Path(__file__).resolve().parents[2]
ops = run_path(str(root/'rr28/ops.py'))
R = ops['load'](Path(sys.argv[1])/'45.txt',708)
O,E,M = ([p for p in R if ops['small_chart'](p)==c] for c in 'OEM')
small = [[(E+M)[int(i)] for i in row.split()]
         for row in (root/'rr29/review/shifted.txt').read_text().splitlines()]
trits = range(3)


def shear(p,B,i):
    # X and Y are grid equations. Keep all other jets and Z fixed.
    X,Y = p[4],-p[4]-p[25]
    z = list(p)
    z[14] = (p[14]-B*(X-Y)+i*Y)%3
    z[35] = (p[35]+B*(X-Y)+i*Y)%3
    return tuple(z)


def labels(W):
    fibers = defaultdict(list)
    for p in W:
        x,s,w = p[0],p[21],p[26]
        assert (p[4],p[25])==(x,s)
        fibers[x,s,w].append(p)
    assert sorted(map(len,fibers.values()))==[2]*4+[3]*2+[4]*2+[81]*2
    # Check that the grid linear equations restrict to exactly these labels.
    basis = {}
    for j in (0,21,26):
        assert ops['insert'](basis,ops['pack'](p[j] for p in W))
    for col in zip(*(ops['restrictions'](p)[:-1] for p in W)):
        assert not ops['insert'](basis,ops['pack'](col))
    return fibers


def signature(W):
    key = set()
    for (x,s,w),fiber in labels(W).items():
        n = len(fiber)
        assert all(p[5]==(w if n in (4,81) else -w%3) for p in fiber)
        if n in (2,3):
            assert all(p[8]==p[11]==p[17]==0 for p in fiber)
            if n==2:
                assert x==s and w and {p[20] for p in fiber}=={0,x}
            else:
                assert s!=x and not w
            continue
        assert x!=s and w and all(p[8]==-x%3 for p in fiber)
        if n==4:
            J,K = (x*fiber[0][j]%3 for j in (11,17))
            assert all((x*p[11]%3,x*p[17]%3)==(J,K) for p in fiber)
            (A,a),(C,c) = Counter(x*p[20]%3 for p in fiber).most_common()
            assert (a,c)==(3,1)
            key.add((-w*x%3,J,K,A,C))
    result, = key
    return result


axes = [tuple(int(j==k) for j in range(43)) for k in range(43)]
for B,i in product(trits,repeat=2):
    for p in axes:
        assert shear(shear(p,B,i),-B,-i)==p
        if not (p[4] or p[25]):
            assert shear(p,B,i)==p

seen = set()
counts = Counter()
for sig in (1,2):
    H = [p for p in O if p[0]*p[26]%3==sig]
    for J,K,A,C in product(trits,repeat=4):
        if A==C:
            continue
        T = [p for p in O if p[0]*p[26]%3!=sig and
             (p[0]*p[11]%3,p[0]*p[17]%3)==(J,K)]
        def sites(B,i):
            return frozenset(H+small[i]+[p for p in T if p[0]*p[20]%3==A or
                             (p[0]*p[20]%3,p[0]*p[14]%3)==(C,B)])
        target = sites(0,0)
        for B,i in product(trits,repeat=2):
            W = sites(B,i)
            assert len(W)==184 and W not in seen
            seen.add(W)
            assert {shear(p,B,i) for p in W}==target
            key = signature(W)
            assert key==(sig,J,K,A,C)
            counts[sum(not p[20] for p in W),key] += 1

assert len(seen)==972 and len(counts)==108 and set(counts.values())=={9}
for n in (64,66,70):
    keys = [k for size,k in counts if size==n]
    assert len(keys)==36
    print(n,'site orbits',len(keys),'supports per orbit',9,'supports',9*len(keys))
