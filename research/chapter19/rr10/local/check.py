"""RR10. Local test rows on stdout, per-block certificates on stderr."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

ROOT = Path(__file__).resolve().parents[2]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))%3


def times(a,b):
    return tuple(x*y%3 for x,y in zip(a,b))


def span(vectors):
    pivots={}
    for v in vectors:
        for i in range(len(v)):
            u=v[i]
            if not u:
                continue
            if i not in pivots:
                pivots[i]=tuple(x*u%3 for x in v)
                break
            v=tuple((x-u*y)%3 for x,y in zip(v,pivots[i]))
    return list(pivots.values())


def planes(points):
    # Enumerate affine spans of noncollinear triples inside this small block.
    live=set(points)
    masks=set()
    for a,b,c in combinations(points,3):
        P={tuple((u+i*(v-u)+j*(w-u))%3 for u,v,w in zip(a,b,c))
           for i,j in product(range(3),repeat=2)}
        if len(P)==9 and P<=live:
            masks.add(tuple(int(p in P) for p in points))
    return sorted(masks)


def coords(p):
    x,s=p[0],p[15]
    if p[3]:
        return (p[5]-p[26])%3,p[5],p[29]
    if x!=s:
        return p[5],p[11],p[14]
    return (1+x*(p[29]-p[14]))%3,p[5],p[14]


def verify_box(points):
    images={coords(p):p for p in points if coords(p)[0]}
    assert len(images)==sum(bool(coords(p)[0]) for p in points)==18
    assert set(images)==set(product((1,2),range(3),range(3)))
    origin=images[1,0,0]
    directions=[tuple((a-b)%3 for a,b in zip(images[key],origin))
                for key in ((2,0,0),(1,1,0),(1,0,1))]
    assert len(span(directions))==3
    for (e,y,t),p in images.items():
        assert p==tuple((u+dot((e-1,y,t),d))%3 for u,d in zip(origin,zip(*directions)))


def analyze(key,points):
    x,s,special=key
    verify_box(points)
    triples=list(map(coords,points))
    e,y,t=zip(*triples)
    tests=[times(e,t)]
    duals=[times(tests[0],times(y,y))]
    if special or x!=s:
        tests.append(times(e,y))
        duals.append(times(tests[1],times(t,t)))
    P=planes(points)
    expected={tuple(int(u==v) for u in e) for v in (1,2)}
    if special:
        assert all(e)
    elif x!=s:
        assert all((p[8]+x*u*u)%3==0 for p,u in zip(points,e))
        expected.add(tuple(int(not u) for u in e))
    else:
        assert set(triples)==set(product((1,2),range(3),range(3)))|{(0,0,j) for j in range(3)}
        expected.update(tuple(int(v==k*u%3) for u,v in zip(e,y)) for k in range(3))
    assert set(P)==expected
    plane_basis=span(P)
    affine=span([(1,)*len(points),*zip(*points)])
    cubic=span(times(times(a,b),c) for a,b,c in product(affine,repeat=3))
    for v in P+tests:
        assert all(dot(v,r)==0 for r in cubic)
    for i,d in enumerate(duals):
        assert all(dot(d,v)==0 for v in P)
        assert [dot(d,v) for v in tests]==[2*int(i==j) for j in range(len(tests))]
    basis=plane_basis+tests
    assert len(span(basis))==len(basis)==len(points)-len(cubic)
    # Check every nonzero quotient class and every plane translate.
    minima=defaultdict(list)
    for coeff in product(range(3),repeat=len(basis)):
        tail=coeff[len(plane_basis):]
        if any(tail):
            minima[tail].append(sum(bool(dot(coeff,p)) for p in zip(*basis)))
    counts=Counter(min(v) for v in minima.values())
    assert counts=={12:3**len(tests)-1}
    print(key,'points',len(points),'cubic',len(cubic),'planes',len(P),'rank',len(plane_basis),
          'additional',len(tests),'class minima',sorted(counts.items()),file=sys.stderr)
    for v in tests:
        assert sum(bool(a) for a in v)==12
        print(' '.join(''.join(map(str,p))+':'+str(a) for p,a in zip(points,v) if a))
    return len(tests)


blocks=defaultdict(list)
for line in (ROOT/'rr8/image/rows.txt').read_text().splitlines():
    raw,h,l,n=line.split()
    if h=='32808':
        continue
    p=tuple(map(int,raw))
    assert (h=='32814')==bool(p[3])
    blocks[p[0],p[15],bool(p[3])].append(p)
assert len(blocks)==6 and sum(map(len,blocks.values()))==132
assert sum(analyze(key,sorted(points)) for key,points in sorted(blocks.items()))==10
