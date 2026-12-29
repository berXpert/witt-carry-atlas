"""Check the degree-two residual group selectors on all possible occupied labels."""
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError('enable assertions')

root = Path(__file__).resolve().parent.parent
groups = {}
for line in (root/'rr8/image/rows.txt').read_text().splitlines():
    key,depth,_,_ = line.split()
    if depth in ('32808','32814'):
        continue
    p = tuple(map(int,key))
    x,s,w,D,q = p[0],p[15],p[20],(p[5]-p[22])%3,p[8]
    assert x and s and D==(-w if s==x else w)%3 and q==(x-s)*w*w%3
    groups.setdefault((x,s,w),[]).append((x,s,w,D,q))
assert len(groups)==12 and sum(map(len,groups.values()))==96


def selector(p,target,k):
    x,s,w,D,q = p
    h,r,b = target
    if h!=r:
        X,W = 2*(x-s)%3,2*(w+D)%3
        return 2*((X*X+h*X)*(1-b*b)+2*b*(W+h*X*W)-W*W+h*q)%3
    X,W = 2*(x+s)%3,2*(w-D)%3
    c = (k*h-b)%3  # b,c and the omitted value -kh sum to zero
    assert c!=b and (c+k*h)%3
    return 2*(b-c)*(W+h*X*W-c*(X*X+h*X))%3


for k in range(3):
    occupied = [g for g in sorted(groups) if g[0]!=g[1] or (g[2]+k*g[0])%3]
    assert len(occupied)==10
    for g,t in product(occupied,repeat=2):
        assert all(selector(p,t,k)==int(g==t) for p in groups[g])
    print('kappa',k,'ten selectors verified on',sum(len(groups[g]) for g in occupied),'possible sites')
