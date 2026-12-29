"""RR9. Split all contained planes by affine labels and enumerate small pieces."""
from collections import defaultdict
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")
base = Path(__file__).resolve().parents[1]
lib = run_path(str(base/'rr3/moments.py'))
insert,times = lib['insert'],lib['times']


def mask(column):
    return tuple(sum(1<<i for i,t in enumerate(column) if t==j) for j in (1,2))


def cubic(points):
    one = (1<<len(points))-1,0
    coords = {1:one}
    for col in zip(*points):
        insert(coords,mask(col))
    span = {1:one}
    for _ in range(3):
        for a,b in product(coords.values(),list(span.values())):
            insert(span,times(a,b))
    return len(span)


def small(points):
    index = {p:1<<i for i,p in enumerate(points)}
    planes = set()
    for a,b,c in combinations(points,3):
        P = {tuple((x+i*(y-x)+j*(z-x))%3 for x,y,z in zip(a,b,c))
             for i,j in product(range(3),repeat=2)}
        if len(P)==9 and P<=index.keys():
            planes.add(sum(index[p] for p in P))
    span = {}
    for row in sorted(planes):
        insert(span,(row,0))
    r = cubic(points)
    assert r+len(span)<=len(points)
    return r,len(planes),len(span)


def main():
    blocks = defaultdict(list)
    for row in (base/'rr8/image/rows.txt').read_text().splitlines():
        raw,h,l,n = row.split()
        p = tuple(map(int,raw))
        x,s = p[0],p[15]
        assert x*s and p[1] in (0,3-x) and p[3] in (0,x)
        assert (p[1]!=0)==(h=='32808') and (p[3]!=0)==(h=='32814')
        delta = (p[5]-p[22])%3 if p[1] else 0
        if p[1]:
            assert delta
        blocks[x,s,p[1],p[3],delta].append(p)

    flat = sum(sum(e)<=3 for e in product(range(3),repeat=8))
    assert flat==157
    flat_count = (3**8-1)*(3**8-3)//((9-1)*(9-3))*3**6
    count_all = 0
    print('block (x,s,U5832,U6480,delta) points cubic planes plane-rank missed')
    residual = []
    totals = defaultdict(list)
    for key,P in sorted(blocks.items()):
        if key[-1]:
            assert len(P)==3**8==len({p[22:] for p in P})
            c,count,r = flat,flat_count,3**8-flat
        else:
            c,count,r = small(P)
            residual.extend(P)
        count_all += count
        print(key,len(P),c,count,r,len(P)-c-r)
        totals[key[:2]].append((len(P),c,r))
    assert len(residual)==132
    print('plane count',count_all)
    print('all residual points cubic',cubic(residual))
    print('sector points sum-cubics sector-cubic plane-rank dual-rank missed')
    for sector,data in sorted(totals.items()):
        n,c,r = map(sum,zip(*data))
        k = 232 if sector[0]==sector[1] else 22  # RR8
        print(sector,n,c,k,r,n-k,n-k-r)
    n,c,r = map(sum,zip(*(a for rows in totals.values() for a in rows)))
    print('pooled',n,c,327,r,n-327,n-327-r)


if __name__=='__main__':
    main()
