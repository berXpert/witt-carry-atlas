"""Read the classified parent orbits and test coordinate separation by differences."""
from itertools import combinations, product
from pathlib import Path
from math import comb
import sys


def differences(file):
    fibers = []
    for line in Path(file).read_text().splitlines():
        fields = line.split()
        if fields[0] in ('single','distinct'):
            break
        if len(fields[0]) == 7:
            sig = fields[0]
            seen = []
            fibers.append((sig,set()))
            continue
        orbit = [tuple(map(int,w)) for w in fields[2:]]
        for x,y in product(orbit,seen):
            fibers[-1][1].add(tuple((a-b)%3 for a,b in zip(x,y)))
        seen.extend(orbit)
    assert len(fibers)==24 and sum(bool(ds) for sig,ds in fibers)==7
    return fibers


def move(d,h,c):
    # Coefficients of (t + c t^(1+h))^i in the absolute window.
    out = [0]*27
    for i,a in enumerate(d):
        if a:
            for k in range((26-i)//h+1):
                out[i+k*h] += a*comb(405+i,k)*c**k
    return tuple(x%3 for x in out)


def supports(fibers,uniform):
    result = set()
    for sig,ds in fibers:
        mixed = sig in ('1110000','2110000')
        if uniform:
            for h in range(1,7):
                ds = {move(d,h,c) for d in ds for c in range(3)}
        for d in ds:
            assert all(not a or i==0 or (i>=6 and i%3==0) for i,a in enumerate(d))
            if uniform:
                assert (d[9] or d[18]) if mixed else (d[0] or d[9])
            else:
                assert d[18] if mixed else (d[0]-d[9])%3
            # A final sign preserves support.
            result.add(frozenset(405+i for i,a in enumerate(d) if a))
    return result


def solve(fibers,uniform):
    masks = supports(fibers,uniform)
    for n in range(1,4):
        options = [u for u in combinations(range(405,432),n)
                   if all(m.intersection(u) for m in masks)]
        if options:
            return options


if __name__ == '__main__':
    fibers = differences(sys.argv[1] if len(sys.argv)>1 else '../lifts28/expected.txt')
    assert solve(fibers,False) == [(405,429)]
    assert solve(fibers,True) == sorted(tuple(sorted((405,p,q)))
                                        for p in (414,426) for q in (423,429))
    print('24 fibers, one optimal canonical pair and four optimal uniform triples')
