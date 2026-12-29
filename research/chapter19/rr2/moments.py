"""RR2. Predict from truncated moment spaces, then compare with ghost data."""
from collections import defaultdict
from functools import cache
from itertools import combinations_with_replacement, product
from math import prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("enable assertions")


@cache
def monomials(n):
    # Sorted tuples list variable indices with repetition.
    return tuple(m for d in range(6) for m in combinations_with_replacement(range(n),d)
                 if all(m.count(i)<=2 for i in m))


def reduce_row(piv, row):
    for i in sorted(piv):
        c = row[i]
        if c:
            row = [(x-c*y)%3 for x,y in zip(row,piv[i])]
    return row


def basis(rows):
    piv = {}
    for row in rows:
        v = reduce_row(piv,row)
        for i,c in enumerate(v):
            if c:
                piv[i] = [c*t%3 for t in v]
                break
    return piv


def pullbacks(j,x,z,a,b):
    # At step j the target leading B slot is z. An index of -1 means 1.
    forms = [[(-1,a-b*z*z),(0,1)], [(1,1),(0,a*x)]]
    for i in range(2,2*j,2):
        forms.extend([[(i,1),(i-2,a*x+b*z*a*x),(i-1,b*z)],
                      [(i+1,1),(i,a*x)]])
    index = {m:i for i,m in enumerate(monomials(2*j-2))}
    polys = {():{():1}}
    for m in monomials(2*j):
        if m:
            poly = defaultdict(int)
            for r,c in polys[m[:-1]].items():
                for i,v in forms[m[-1]]:
                    if i>=2*j-2:
                        continue
                    if i<0:
                        t = r
                    elif r.count(i)==2:
                        t = list(r)
                        t.remove(i)
                        t = tuple(t)
                    else:
                        t = tuple(sorted((*r,i)))
                    poly[t] += c*v
            polys[m] = {r:c%3 for r,c in poly.items() if c%3}
        yield [(index[r],c) for r,c in polys[m].items()]


def propagate(x):
    spaces = {(-x)%3:[[1]]}
    for j in range(1,5):
        targets = defaultdict(list)
        for beta,rows in spaces.items():
            for a,b in product((1,2),repeat=2):
                z = (beta-a)%3
                if j==4 and not z:
                    continue
                matrix = list(pullbacks(j,x,z,a,b))
                for row in rows:
                    targets[z].append([sum(row[i]*c for i,c in col)%3 for col in matrix])
        spaces = {z:list(basis(rows).values()) for z,rows in targets.items()}
    return spaces


def evaluate(p,m):
    return prod(p[i] for i in m)%3


def predict(x):
    for s,rows in sorted(propagate(x).items()):
        previous = [()]
        for k in range(1,5):
            n = 2*k
            ms = monomials(n)
            indices = [i for i,m in enumerate(monomials(8)) if not m or m[-1]<n]
            piv = basis([row[i] for i in indices] for row in rows)
            ranks = [sum(len(ms[i])<=d for i in piv) for d in range(6)]
            assert ranks[-2]==ranks[-1]
            points = []
            for p in previous:
                for pair in product(range(3),repeat=2):
                    t = p+pair
                    if not any(reduce_row(piv,[evaluate(t,m) for m in ms])):
                        points.append(t)
            assert len(points)==len(piv)
            previous = points
            yield (x,s,k), (points,[ms[i] for i in sorted(piv)],ranks)


def check(predictions, path):
    observed = defaultdict(set)
    for line in path.read_text().splitlines():
        w,x,s,slots,h = line.split()
        for k in range(1,5):
            observed[int(x),int(s),k].add(tuple(map(int,slots[:2*k])))
    assert set(predictions)==set(observed)
    for key,(points,ms,ranks) in predictions.items():
        assert points==sorted(observed[key])
        # Coefficients in the zero extension by point masses. Complement
        # exponents e correspond to powers 2-e in the delta polynomial.
        # Coefficients for e=0,1,2 are -1, 2p, 1-p^2 respectively.
        n = len(points[0])
        for d,r in enumerate(ranks):
            constraints = [[evaluate(p,m) for p in points] for m in ms if len(m)<=d]
            direct = [[prod((-1,2*t,1-t*t)[i] for t,i in zip(p,e))%3 for p in points]
                      for e in product(range(3),repeat=n) if sum(e)<=d]
            assert len(basis(direct))==r==len(basis(constraints))==len(basis(direct+constraints))
        print(*key, 'points',len(points),'ranks',*ranks,'dual',*(len(points)-r for r in ranks))


if __name__=='__main__':
    predictions = dict(item for x in (1,2) for item in predict(x))
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('ghost')/'rows.txt'
    check(predictions,path)
