"""RR19. Exhaust the two halves, solve the A moments and recover allocation."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")

F, signs = range(3), (1,2)
directions = [d for d in product(F, repeat=3) if next(filter(bool,d),0)==1]
source = Path(__file__).resolve().parents[2]/'rr14/allocations.txt'
alloc = {}
for line in source.read_text().splitlines()[1:]:
    label, _, state, *counts = line.split()
    if state.startswith('witness-'):
        alloc[tuple(map(int,counts))] = label
assert len(alloc)==3


def half(j,s,t):
    # One singleton block and one split block. Tuple order D,q,mB,mC.
    i,h = [v for v in F if v!=t]
    return [(-j%3,s,0,j), (j,(i+s)%3,(i-h)%3,j*h*(i-h)%3),
            (j,(h+s)%3,(h-i)%3,j*i*(h-i)%3)]


def normalize(v):
    k = next(filter(bool,v))
    return tuple(k*a%3 for a in v)


def columns(cells,places):
    # Every triple must supply a pure A column. Its remaining columns
    # are the two shifts by the first moment, up to column scaling.
    counts = Counter()
    for k,(_,_,_,b,c) in enumerate(cells):
        if k in places:
            counts.update((1,r*b%3,r*c%3) for r in F)
        else:
            counts[normalize((0,b,c))] += 2
    return tuple(counts[v] for v in directions)


def shifts(cells):
    # Change n_BC by c times m in each cell. Hold moments of 1,x,D fixed.
    for c in product(F,repeat=6):
        if all(sum(t*p[k]*(1,p[0],p[1])[a] for t,p in zip(c,cells))%3==0
               for k in (3,4) for a in range(3)):
            yield c


layouts = Counter()
placements = Counter()
for (j,s,t),neg in product(product(signs,F,F),repeat=2):
    pos = half(j,s,t)
    other = half(*neg)
    if any(sum(f(p[0],p[1])*p[k] for p in pos+other)%3
           for k in (2,3) for f in (lambda d,q:d*q,lambda d,q:q*q)):
        continue
    assert neg==tuple(-a%3 for a in (j,s,t))
    cells = [(x,*p) for x,block in zip(signs,(pos,other)) for p in block]
    label = {0:'01',1:'26',2:'18'}[j*t%3]
    layouts[label] += 1
    assert set(shifts(cells))=={tuple(t*p[0]%3 for p in cells) for t in F}
    for S in F:
        accepted = 0
        for idx in combinations(range(6),2):
            for weights in product(signs,repeat=2):
                if (sum(weights)+S)%3:
                    continue
                if any(sum(cells[k][a]*n for k,n in zip(idx,weights))%3!=b
                       for a,b in enumerate((0,0,2))):
                    continue
                profile = columns(cells,idx)
                if profile not in alloc:
                    continue
                assert alloc[profile]==label
                accepted += 1
        assert accepted==1+(S==0)
        placements[label,S] += accepted
assert layouts=={'01':6,'18':6,'26':6}
print('324 pairs of halves, 18 compatible antipodal layouts')
for name in sorted(layouts):
    print(name,'layouts',layouts[name],'placements by residual sum',
          *(placements[name,S] for S in F))

print("all 18 layouts have exactly three second-moment shifts per placement")
