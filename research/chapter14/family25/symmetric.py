"""Symmetric four-entry majorant and a sharpness example."""
from ast import literal_eval
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from pathlib import Path

if not __debug__:
    raise RuntimeError("assertions required")


def dual(t):
    a,b,c,d,e,f = t
    h = sum(bool(x) for x in (a*f,b*e,c*d))
    s = sum(bool(x) for x in t)
    bound = 40-16*s+4*comb(s,2)-12*h+8*h*(s-2)-4*comb(s,4)
    worst = 4-4*(h==1)+36*(s==0)
    assert bound==worst+20*(s==1)+8*(s==2 and h==0)
    return bound


def lines(t):
    a,b,c,d,e,f = t
    return 4*((a*f-b*e+c*d)%3==0)+36*(not any(t))


maximum = Counter()
for t in product(range(3),repeat=6):
    mask = tuple(map(bool,t))
    maximum[mask] = max(maximum[mask],lines(t))
    assert lines(t)<=dual(t)
models = [{m:w[sum(m)] for m in maximum} for w in
          ((1,2,4,8,16,32,64),(9,0,0,18,0,54,36))]
for S in combinations(range(6),4):
    hist = []
    for model in models:
        H = Counter()
        for m,n in model.items():
            H[tuple(m[i] for i in S)] += n
        hist.append(H)
    assert hist[0]==hist[1]
for model in models:
    assert sum(model.values())==729
    assert sum(n*dual(m) for m,n in model.items())==2376
assert sum(n*maximum[m] for m,n in models[1].items())==2376
print("Sharp for independent trit zero marginals",Q(2376,729))
here = Path(__file__).resolve().parent
print("panel count dual_total dual_mean actual_total")
for panel in (23,24,25):
    path = here/'entries.txt' if panel==25 else here.parent/'family24'/'entries.txt'
    data = [r[-1] for r in map(literal_eval,path.read_text().splitlines()) if r[0]==panel]
    total = sum(map(dual,data))
    print(panel,len(data),total,Q(total,len(data)),sum(map(lines,data)))
