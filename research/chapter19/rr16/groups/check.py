"""Construct all 72 allocations of residual labels and grid excess."""
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")

root = Path(__file__).resolve().parents[2]
depth = {tuple(map(int,key)):int(h) for key,h,_,_ in
         (line.split() for line in (root/'rr8/image/rows.txt').read_text().splitlines())}
old = [{tuple(map(int,t[:30])):int(t[-1]) for t in line.split()}
       for line in (root/'rr14/rows.txt').read_text().splitlines()]
dirs = [v for v in product(range(3),repeat=3) if next(filter(bool,v),0)==1]


def build(index,k,signs):
    A,B,C = old[3*index:3*index+3]
    a,c = {},{}
    # On the grid choose the line of weight opposite to the sum flipped on R.
    compensate = signs.count(2)%3
    for p,v in A.items():
        flip = (v==compensate) if p[1] else (signs[p[20]]==2)
        if flip:
            a[tuple(-i%3 for i in p)] = -v%3
        else:
            a[p] = v
    for p,v in C.items():
        if not p[1] and p[0]==p[15]:
            q = list(p)
            q[20] = (p[20]-k*p[0])%3
            q[5] = -q[20]%3
            p = tuple(q)
        c[p] = v
    return a,B,c


@lru_cache(None)
def audit(row):
    assert all(p in depth and v in (1,2) for p,v in row)
    R = [(p,v) for p,v in row if depth[p]!=32808]
    for n in range(4):
        for term in combinations_with_replacement(range(30),n):
            assert sum(v*prod(p[i] for i in term) for p,v in row)%3==0
    return tuple(sum(v*prod(p[i] for i in term) for p,v in R)%3
                 for term in ((8,14,14),(8,14),(5,14)))


def verify(rows,k,signs):
    assert [audit(tuple(sorted(row.items()))) for row in rows]==[(1,0,0),(0,1,0),(0,0,1)]
    sites = set().union(*rows)
    G = {p for p in sites if depth[p]==32808}
    assert len(sites)==37 and len(G)==14
    groups = {}
    for p in sites-G:
        assert depth[p]!=32814
        groups.setdefault((p[0],p[15],p[20]),[]).append(p)
    expected = {}
    for x,w in product((1,2),range(3)):
        expected[x,-x%3,w] = 3 if signs[w*x%3]==x else 2
        if (w+k*x)%3:
            expected[x,x,w] = 2
    assert {g:len(ps) for g,ps in groups.items()}==expected
    for (x,s,w),ps in groups.items():
        assert len({p[14] for p in ps})==len(ps)
        m = tuple(sum(row.get(p,0)*p[14] for p in ps)%3 for row in rows)
        assert m==((0,0,(k*x+w)%3) if s==x else (0,-x%3,-w%3))
    return tuple(sum(sum(v*row.get(p,0) for v,row in zip(d,rows))%3!=0
                     for p in G) for d in dirs)


if __name__=='__main__':
    for i,name in enumerate(('01','18','26')):
        ref = verify(build(i,0,(1,1,1)),0,(1,1,1))
        for k,signs in product(range(3),product((1,2),repeat=3)):
            assert verify(build(i,k,signs),k,signs)==ref
        print(name,'all 3 omissions and 8 triple sign choices passed')
    print(audit.cache_info().currsize,'distinct rows checked against 5456 monomials each')
