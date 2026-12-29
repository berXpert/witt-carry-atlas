"""RR11. Pure residual lines and all possible mixed restrictions."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError('enable assertions')

BASE = Path(__file__).resolve().parents[2]
lib = run_path(str(BASE/'rr10/construct.py'))
add,mask,insert,digit = [lib[k] for k in ('add','mask','insert','digit')]
grid,blocks = lib['load']()
G = set(grid.values())
R = sorted(p for B in blocks.values() for p in B)
idx = {p:i for i,p in enumerate(R)}
assert len(G)==26244 and len(idx)==132 and G.isdisjoint(idx)


def delta(p):
    return (p[5]-p[22])%3


def grid_span(p):
    # The linear hull of all four RR8 spaces. x and delta may vanish.
    x = p[0]
    q = [x,-x,x,0,0,p[5],x]+[-v for v in p[22:]]+[x,0,x,0,0,0,-x,*p[22:]]
    q[8]+=x
    q[11]-=p[22]
    q[14]-=p[23]+x
    return all((a-b)%3==0 for a,b in zip(p,q))


def mixed(lines):
    counts = Counter()
    for d,L in lines.items():
        if d[0] or delta(d) or not grid_span(d):
            continue
        n = 0
        for a,b in combinations(L,2):
            u,v = a[0],b[0]
            e = -u[0]*v[0]%3
            w = add(u,v,e)
            if not grid_span(w):
                continue
            assert w[0]==w[15]==w[20]==0
            # Complete the two residual lines with two grid lines.
            j,k = next((j,k) for j,k in product((1,2),repeat=2)
                       if (j+e*k)%3==delta(w))
            g = grid[u[0],j,w[22:]]
            h = grid[v[0],k,(0,)*8]
            assert add(g,h,e)==w
            gl = [add(g,d,i) for i in range(3)]
            hl = [add(h,d,i) for i in range(3)]
            assert set(gl+hl)<=G and len(set(gl+hl))==6
            n += 1
            yield {p:(1 if p in a else e) for p in a+b}
        counts[d[11],d[14]] += n
        print('direction U18,U27',d[11],d[14],'lines',len(L),'mixed pairs',n)
    assert sorted(counts.values())==[30,30,30,36]


def bits(row):
    return mask(row.get(p,0) for p in R)


def moments(row,basis):
    return mask(sum(t*digit(v,idx[p]) for p,t in row.items()) for v in basis.values())


def pairing(row):
    return tuple(sum(w*a for p,w in row.items() if p in idx
                     for a in [test(p)])%3 for test in
                 (lambda p:p[8]*p[14]**2,lambda p:p[5]*p[14],lambda p:p[8]*p[14]))


def main():
    assert all(grid_span(p) and p[0] and delta(p) for p in G)
    assert all(p[1]==p[22]==0 and (p[8]-(p[0]-p[15])*p[20]**2)%3==0 for p in R)
    lines = lib['families'](R)
    affine,quad,cubic = lib['evaluation'](R)
    K = lib['vanishing'](R,affine,quad)
    assert (len(cubic),len(K))==(79,71)
    print('residual lines',sum(map(len,lines.values())),'directions',len(lines))
    planes = set()
    pure = []
    for d,L in lines.items():
        buckets=defaultdict(list)
        # Quotient by the common direction. Each pair determines one center.
        for a,b in combinations(L,2):
            center = min(tuple((-i-j)%3 for i,j in zip(a[0],v)) for v in b)
            if center in idx:
                third = [add(center,d,i) for i in range(3)]
                if set(third)<=idx.keys():
                    planes.add(tuple(sorted((*a,*b,*third))))
            for c,f in buckets[center]:
                row={p:t for line,t in ((a,1),(b,1),(c,2),(f,2)) for p in line}
                assert len(row)==12
                pure.append(row)
            buckets[center].append((a,b))
    span = {}
    for plane in sorted(planes):
        assert len(plane)==9
        insert(span,bits(dict.fromkeys(plane,1)))
    assert (len(planes),len(span))==(20,18)
    print('residual planes',len(planes),'rank',len(span))
    assert len(pure)==len({bits(row) for row in pure})==1521
    alone = {}
    for row in pure:
        assert moments(row,cubic)==(0,0)
        insert(alone,bits(row))
        insert(span,bits(row))
    assert len(alone)==len(span)==53
    print('pure rows',len(pure),'rank',len(alone),'modulo planes',len(span)-18)
    bridge = list(mixed(lines))
    assert len(bridge)==len({bits(row) for row in bridge})==126
    images,projections = {},{}
    for row in bridge:
        assert moments(row,K)==(0,0)
        assert pairing(row)==(0,0,0)
        insert(projections,bits(row))
        insert(images,moments(row,cubic))
        insert(span,bits(row))
    assert (len(projections),len(images),len(span))==(24,5,58)
    print('mixed restrictions',len(bridge),'rank',len(projections),
          'cubic moment rank',len(images),'combined',len(span))
    tests = (BASE/'rr10/rows.txt').read_text().splitlines()
    assert len(tests)==415
    matrix = []
    for i,line in enumerate(tests,1):
        row = {tuple(map(int,p)):int(w) for p,w in
               (token.split(':') for token in line.split())}
        assert set(row)<=idx.keys()|G
        values = pairing(row)
        if i<=412:
            assert not any(values)
        else:
            print('RR10',i,values)
            matrix.append(values)
    assert matrix==[(2,0,0),(0,1,1),(0,2,1)]
    assert len({tuple(sum(r*v for r,v in zip(a,c))%3 for c in zip(*matrix))
                for a in product(range(3),repeat=3)})==27


if __name__=='__main__':
    main()
