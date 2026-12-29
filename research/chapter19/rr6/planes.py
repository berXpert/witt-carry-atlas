"""Find sparse full-jet plane tests and verify their projections."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")
base = Path(__file__).resolve().parents[1]
lib = run_path(str(base/'rr5/budget.py'))
insert = run_path(str(base/'rr3/moments.py'))['insert']


def classes(rows,k):
    fibers = defaultdict(set)
    for p,h in rows:
        fibers[p[:2*k]].add(h)
    groups = []
    for block in fibers.values():
        block = block.copy()
        for g in groups.copy():
            if g & block:
                block |= g
                groups.remove(g)
        groups.append(block)
    groups = sorted(map(sorted,groups))
    return groups, {p:next(i for i,g in enumerate(groups) if hs <= set(g))
                    for p,hs in fibers.items()}


def candidates(labels):
    for family in lib['lines'](sorted(labels)).values():
        lookup = {p:L for L in family for p in L}
        for a,b in combinations(family,2):
            c = lookup.get(lib['third'](a[0],b[0]))
            if c and b<c:
                yield a[0],a[1],b[0]


def plane(triple):
    a,b,c = triple
    return {tuple((x+i*(y-x)+j*(z-x))%3 for x,y,z in zip(a,b,c))
            for i in range(3) for j in range(3)}


def row(points,labels,m):
    r = [0]*m
    for p in points:
        r[labels[p]] += 1
    return tuple(v%3 for v in r)


def add(piv,r):
    return insert(piv,tuple(sum(1<<i for i,t in enumerate(r) if t==v) for v in (1,2)))


def digits(p):
    return ''.join(map(str,p))


def analyze(s,rows):
    groups,labels = classes(rows,7)
    m = len(groups)
    assert all(((s+p[0]+s*p[1])%3!=0)==(h==30618) for p,h in rows)
    print('xs',s,groups)
    options = {}
    for triple in candidates(labels):
        points = plane(triple)
        assert len(points)==9
        r = row(points,labels,m)
        options.setdefault(r,triple)
    piv = {}
    basis = []
    for r in sorted(options,key=lambda r:(m-r.count(0),r)):
        if add(piv,r):
            assert sorted(t for t in r if t)==[1,2]
            basis.append(plane(options[r]))
            print(digits(r),*(digits(p) for p in options[r]))
    assert len(piv)==m-2
    for k in range(1,8):
        groups,labels = classes(rows,k)
        assert groups[0]==[30618]
        piv = {}
        for points in basis:
            projected = [p[:2*k] for p in points]
            r = row(projected,labels,len(groups))
            assert not r[0] and sum(r)%3==0
            if len(set(projected))<9:
                assert not any(r)
            add(piv,r)
        assert len(piv)==len(groups)-2
        print(k,len(groups),len(piv))


sectors = defaultdict(set)
for line in (base/'rr5/ghost/rows.txt').read_text().splitlines():
    w,x,s,p,h,t = line.split()
    sectors[int(x),int(s)].add((tuple(int(x)*int(c)%3 for c in p),int(h)))
for s in (1,2):
    assert sectors[1,s]==sectors[2,3-s]
    analyze(s,sectors[1,s])
