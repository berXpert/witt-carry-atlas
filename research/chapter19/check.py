"""RR1. Direct restriction versus coefficients of supported delta sums."""
from collections import defaultdict
from itertools import product
from math import prod
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")
sparse = run_path(str(Path(__file__).resolve().parents[1]/"chapter18/support/check.py"))


def basis(rows):
    piv = {}
    for row in rows:
        a = list(row)
        for i in range(len(a)):
            c = a[i]
            if not c:
                continue
            if i not in piv:
                piv[i] = [(c*v)%3 for v in a]
                break
            a = [(v-c*w)%3 for v,w in zip(a,piv[i])]
    return list(piv.values())


def rank(rows):
    return len(basis(rows))


def profile(groups):
    points = sorted(groups)
    n = len(points[0])
    m = len(points)
    count = sum(map(len, groups.values()))
    exps = sorted(product(range(3),repeat=n), key=sum)
    # Delta at a is 1-(X-a)^2, in increasing degree.
    def delta(a,e):
        return (1-a*a,2*a,-1)[e]
    columns = [[prod(x**i for x,i in zip(p,e))%3 for p in points] for e in exps]
    coeffs = [[prod(delta(x,i) for x,i in zip(p,e))%3 for p in points] for e in exps]
    depths = sorted({h for hs in groups.values() for h in hs})
    degree = {}
    ranks = []
    for d in range(2*n+1):
        ambient = sum(sum(e)<=d for e in exps)
        image = basis(columns[:ambient])
        # Kill coefficients above 2n-d-1 in the point-mass expansion.
        dual = basis(c for e,c in zip(exps,coeffs) if sum(e)>=2*n-d)
        assert len(image)==len(dual)==rank(image+dual)
        h0, obstruction = ambient-len(image), m-len(dual)
        assert h0-obstruction == ambient-m
        assert h0-(obstruction+count-m) == ambient-count
        ranks.append(len(image))
        for h in depths:
            if any(h in hs and len(set(hs))>1 for hs in groups.values()):
                continue
            target = [int(h in groups[p]) for p in points]
            if rank(image+[target])==len(image):
                degree.setdefault(h,d)
    assert ranks[-1]==m
    return (count,m,ranks,[degree.get(h,'conflict') for h in depths])


def study(j,x,s,k):
    groups = defaultdict(list)
    for _,a,b in sparse['histories'](j):
        if (a[0],b[0])!=(x,s):
            continue
        idx = sparse['first'](a,b)
        assert idx is not None
        M = 3**j
        h = 15*M-M//3**idx
        p = tuple(z for pair in zip(a[1:k+1],b[1:k+1]) for z in pair)
        groups[p].append(h)
    if k==3:
        assert all(p[-1]==0 for p in groups)
        assert len(groups)==len({p[:4] for p in groups})
        for d in range(9):
            rows = [[prod(z**i for z,i in zip(p,e))%3 for p in groups]
                    for e in product(range(3),repeat=4) if sum(e)<=d]
            if rank(rows)==rank(rows+[[p[4] for p in groups]]):
                print('A80 minimum degree on second image',x,s,d)
                break
    result = profile(groups)
    print(2*j+1,x,s,k,*result)
    return result


print('units x s pairs words points ranks from degree 0 | degrees by increasing h')
assert study(2,2,1,1)==(8,6,[1,3,5,6,6],[2,2])
for s in (1,2):
    for k in (1,2,3):
        a = study(3,1,s,k)
        assert a==study(3,2,3-s,k)
