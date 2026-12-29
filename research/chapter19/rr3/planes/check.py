"""RR3. Affine planes and the ternary cubic obstruction."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, product
from math import prod
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")


def planes(Y):
    # A plane consists of three parallel lines whose images in the quotient
    # by their common direction sum to zero.
    third = lambda a,b: tuple((-x-y)%3 for x,y in zip(a,b))
    lines = defaultdict(list)
    points = set(Y)
    for p,q in combinations(Y,2):
        r = third(p,q)
        if q<r and r in points:
            direction = tuple((y-x)%3 for x,y in zip(p,q))
            lines[direction].append((p,q,r))
    hits = defaultdict(int)
    pairs = []
    for family in lines.values():
        lookup = {x:line for line in family for x in line}
        partial = defaultdict(list)
        for a,b in combinations(family,2):
            c = lookup.get(third(a[0],b[0]))
            if c and b<c:
                hits[tuple(sorted(a+b+c))] += 1
            if not c:
                line = tuple(sorted(third(a[0],p) for p in b))
                partial[line].append(set(a+b))
        for copies in partial.values():
            pairs.extend(combinations(copies,2))
    assert all(k==4 for k in hits.values())
    return sorted(hits),pairs


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))%3


def insert(basis,row):
    for i in range(len(row)):
        c = row[i]
        if not c:
            continue
        if i not in basis:
            basis[i] = [v*c%3 for v in row]
            return True
        row = [(x-c*y)%3 for x,y in zip(row,basis[i])]
    return False


def kernel(basis,n):
    for i in range(n):
        if i not in basis:
            v = [0]*n
            v[i] = 1
            for j in sorted(basis,reverse=True):
                v[j] = -dot(v,basis[j])%3
            yield v


def trits(p):
    return ''.join(map(str,p))


def check(x,s,k,words):
    fibers = defaultdict(dict)
    for w,p,h in words:
        fibers[p[:2*k]][w] = h
    Y = sorted(fibers)
    conflicts = sum(len(set(f.values()))>1 for f in fibers.values())
    cubic = {}
    for d in range(4):
        for m in combinations_with_replacement(range(2*k),d):
            insert(cubic,[prod(p[i] for i in m)%3 for p in Y])
    sums = {}
    allplanes,pairs = planes(Y)
    independent = []
    for plane in allplanes:
        row = [int(p in plane) for p in Y]
        assert not any(dot(row,v) for v in cubic.values())
        if insert(sums,row):
            independent.append(plane)
    defect = len(Y)-len(cubic)
    augmented = dict(sums)
    differences = []
    for a,b in pairs:
        row = [(int(p in a)-int(p in b))%3 for p in Y]
        assert not any(dot(row,v) for v in cubic.values())
        if insert(augmented,row):
            differences.append(row)
    print(f'x={x} s={s} k={k} |Y|={len(Y)} mixed={conflicts} cubic={len(cubic)} '
          f'defect={defect} planes={len(allplanes)} rank={len(sums)} '
          f'pairs={len(pairs)} augmented={len(augmented)}')
    assert len(sums)<=len(augmented)<=defect
    if len(sums)==defect:
        # In a sorted plane, indices 0,1,3 always span. The first point
        # outside the first parallel line has index 3.
        basis = []
        for plane in independent:
            p,q,r = plane[0],plane[1],plane[3]
            assert set(plane)=={tuple((a+i*(b-a)+j*(c-a))%3 for a,b,c in zip(p,q,r))
                                for i,j in product(range(3),repeat=2)}
            basis.append('/'.join(map(trits,(p,q,r))))
        print('basis', ' '.join(basis) or 'empty')
        return
    if x==s:
        def coord(u,r,z):
            return tuple(x*t%3 for t in (u,2,r,2,r+1+z*u))+(0,)*(2*k-5)
        planes2 = [{coord(u,r,z) for u,r in product(range(3),repeat=2)} for z in (0,1)]
        a,b = planes2
        assert a-set(Y)==b-set(Y)==a&b and len(a&b)==3
        weight = [(int(p in a)-int(p in b))%3 for p in Y]
        q = tuple(x*t%3 for t in (0,2,0,2,2))+(0,)*(2*k-5)
        f = [(int(p==coord(1,0,0))-int(p==q))%3 for p in Y]
        assert q in Y
    else:
        assert not allplanes
        weight = min(kernel(cubic,len(Y)),key=lambda row:sum(bool(t) for t in row))
        i = next(j for j,v in enumerate(weight) if v)
        f = [int(j==i)*weight[i] for j in range(len(Y))]
    assert not any(dot(weight,v) for v in cubic.values())
    assert not any(dot(f,v) for v in sums.values())
    assert dot(weight,f)==1
    print('Y',' '.join(map(trits,Y)))
    print('w',trits(weight),'f',trits(f))
    for row in differences:
        print('extra',trits(row))
    if len(augmented)<defect:
        # A separate counterexample even after adding the differences.
        for v in kernel(cubic,len(Y)):
            if insert(augmented.copy(),v):
                g = next(u for u in kernel(augmented,len(Y)) if dot(v,u))
                assert not any(dot(v,z) for z in cubic.values())
                assert not any(dot(g,z) for z in augmented.values())
                print('beyond',trits(v),'test',trits(g),'pairing',dot(v,g))
                break
        else:
            raise AssertionError("missing residual witness")


support = run_path(str(Path(__file__).resolve().parents[3] / 'chapter18/support/check.py'))
sectors = defaultdict(list)
for w,A,B in support['histories'](5):
    if B[0]:
        j = support['first'](A,B)
        slots = tuple(z for pair in zip(A[1:],B[1:]) for z in pair)
        sectors[A[0],B[0]].append((w,slots,3645-3**(5-j)))
for (x,s),words in sorted(sectors.items()):
    for k in range(1,6):
        check(x,s,k,words)
