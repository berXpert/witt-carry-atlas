"""RR4 before-plane estimate from counts of complete parallel lines."""
from collections import defaultdict
from itertools import combinations
from math import comb
from pathlib import Path
from runpy import run_path


def histories():
    support = run_path(str(Path(__file__).resolve().parents[3]/'chapter18/support/check.py'))
    sectors = defaultdict(list)
    for w,A,B in support['histories'](6):
        if B[0]:
            j = support['first'](A,B)
            slots = tuple(z for pair in zip(A[1:],B[1:]) for z in pair)
            h = 10935-3**(6-j) if j is not None else None
            sectors[A[0],B[0]].append((w,slots,h))
    return sectors


def third(a,b):
    return tuple((-x-y)%3 for x,y in zip(a,b))


def lines(Y):
    groups = defaultdict(list)
    points = set(Y)
    for a,b in combinations(Y,2):
        c = third(a,b)
        if b<c and c in points:
            direction = tuple((v-u)%3 for u,v in zip(a,b))
            groups[direction].append((a,b,c))
    return groups


def bounds(groups,n,k):
    sizes = list(map(len,groups.values()))
    pairs = sum(comb(l,2) for l in sizes)
    shared = sum(comb(l,2)*max(0,l//2-1) for l in sizes)//2
    rows = pairs//12+shared+comb(2*k+3,3)
    return [n,comb(n,2),len(sizes),sum(sizes),max(sizes),pairs,shared,rows*n]


if __name__=='__main__':
    print('x s k N point_pairs directions lines max_parallel parallel_pairs shared_bound elimination_bound')
    for (x,s),words in sorted(histories().items()):
        for k in range(1,7):
            Y = sorted({p[:2*k] for w,p,h in words})
            print(x,s,k,*bounds(lines(Y),len(Y),k))
