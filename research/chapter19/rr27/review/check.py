"""Direct degree-by-degree check of the RR27 horizontal witness and full census."""
from collections import Counter
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=3:
    raise SystemExit('usage: python3 -B check.py 51.txt witness.txt')

review = run_path(str(Path(__file__).resolve().parents[2]/'rr26/review/check.py'))
load,small_chart,restrictions,pack,insert,multiply = (
    review[k] for k in ('load','small_chart','restrictions','pack','insert','multiply'))


def children(p):
    # RR25 fiber table in (a,b) coordinates.
    chart = small_chart(p)
    D = (p[37]-p[0]*p[23]*p[14])%3
    for a in range(3):
        for b in range(3):
            if chart=='O' and b or chart=='T' and a:
                continue
            if chart=='M' and D==p[45] and b!=(a if p[0]==p[23] else 0):
                continue
            yield p+(a,b)


def grid_equations(q):
    *linear,quad = restrictions(q[:-2])
    return [*linear,q[-1],quad]


def ranks(pts):
    # Compute C and K on the lifted sites, with b as one more grid generator.
    coords,C,K = {},{},{}
    for col in zip(*pts):
        insert(coords,pack(col))
    *forms,quad = map(pack,zip(*map(grid_equations,pts)))
    last_C = [insert(C,((1<<len(pts))-1,0))]
    last_K = []

    def grow(basis,last,seeds):
        new = []
        for seed in seeds:
            if row:=insert(basis,seed):
                new.append(row)
        for f in last:
            for g in coords.values():
                if row:=insert(basis,multiply(f,g)):
                    new.append(row)
        return new

    yield len(C),len(K)
    for d in range(1,13):
        last_C = grow(C,last_C,[])
        last_K = grow(K,last_K,{1:forms,2:[quad]}.get(d,[]))
        assert all(not insert(C,k) for k in last_K)
        yield len(C),len(K)
    assert len(K)==len(pts)


R,W = load(sys.argv[1],720),load(sys.argv[2],192)
assert set(W)<=set(R)
full = {q for p in R for q in children(p)}
witness = {p+(a,0) for p in W for a in range(3)}
assert len(full)==2520 and len(witness)==576 and witness<=full
for name,pts in [('witness',witness),('full',full)]:
    print(name,len(pts),sorted(Counter(small_chart(q[:-2]) for q in pts).items()))
    C,K = zip(*ranks(sorted(pts)))
    print('C',*C)
    print('K',*K)
    cost = [c-k for c,k in zip(C,K)]
    print('cost',*cost)
    assert cost==[1,9,28,56,84,100,97,75,45,20,6,1,0]
