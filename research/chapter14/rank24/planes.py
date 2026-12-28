"""Plane signs over F3. Inputs follow the fixed order in C14.166."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Assertions required")

edges = list(combinations(range(4),2))
opposites = [(0,5),(1,4),(2,3)]
cycles = [set(range(6))-set(p) for p in opposites]

def matching(x):
    a,b,c,d,e,f = x
    return (a*f,-b*e,c*d)

def signs(x):
    for s in product((-1,1),repeat=4):
        yield tuple(t*s[i]*s[j] for t,(i,j) in zip(x,edges))

def canonical(x):
    first = next(t for t in x if t)
    return tuple(t*first for t in x)

def kind(S):
    if len(S)!=3:
        return str(len(S))
    return "3 triangle" if len({v for i in S for v in edges[i]})==3 else "3 star"

groups = defaultdict(set)
for w in product((-1,0,1),repeat=6):
    if any(w) and sum(matching(w))%3==0:
        groups[frozenset(i for i,t in enumerate(w) if t)].add(canonical(w))
for S,Q in groups.items():
    assert {canonical(y) for y in signs(next(iter(Q)))}==Q
assert sum(map(len,groups.values()))==130
print("support, edge sets, planes")
for k in sorted({kind(S) for S in groups}):
    sizes=[len(Q) for S,Q in groups.items() if kind(S)==k]
    print(k,len(sizes),sum(sizes))

def line_test(x):
    m = matching(x)
    h = 3-m.count(0)
    sig = sum(a*b for a,b in combinations(m,2))
    base = (4,0,2,1)[h]+36*(not any(x))
    correction = (0,0,-2,1)[h]*sig
    L = 4*(sum(m)%3==0)+36*(not any(x))
    assert base+correction==L
    assert all(matching(y) in (m,tuple(-a for a in m)) for y in signs(x))
    return h,base,correction,L

def score(x):
    h,base,correction,L = line_test(x)
    c = [2-3*bool(t) for t in x]
    table = Counter()
    for S,Q in groups.items():
        direct = sum(3*(sum(a*b for a,b in zip(x,w))%3==0)-1 for w in Q)
        w = next(iter(Q))
        empty = 2*prod(c[i] for i in S)
        cyc = 18*sum(prod(w[i]*x[i] for i in C)*prod(c[i] for i in S-C)
                    for C in cycles if C<=S)
        assert (1<<len(S))*direct==len(Q)*(empty+cyc)
        table[kind(S)] += direct
    assert 27*L==40+4*sum(table.values())
    return (h,base,correction,L),table

values={}
for x in product((-1,0,1),repeat=6):
    values[x] = score(x)
print("checked",len(values),"alternating matrices")
table=Counter()
totals=Counter()
for line in Path(sys.argv[1]).read_text().splitlines():
    left,right = line[:-2].rsplit(", [",1)
    M=[list(map(int,row.split(", "))) for row in right.split("; ")]
    x=tuple((M[i][j]+1)%3-1 for i,j in edges)
    assert sum(a*b for a,b in zip(x,(1,1,2,1,1,-1)))%3==int(left.split(", ")[-1])
    (h,b,r,L),contributions=values[x]
    table.update(contributions)
    totals[h,"count"]+=1
    totals[h,"base"]+=b
    totals[h,"signed"]+=r
    totals[h,"lines"]+=L
print("panel signed test sums",sorted(table.items()))
print("active matchings, rows, base, signed correction, lines")
for h in range(4):
    print(h,*(totals[h,key] for key in ("count","base","signed","lines")))
