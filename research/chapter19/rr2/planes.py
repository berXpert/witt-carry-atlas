"""Check the two-plane certificate against integer-ghost observations."""
from collections import Counter
from itertools import product
from math import prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("enable assertions")


def plane(x,k,f):
    return {tuple(x*c%3 for c in f(i,j)[:2*k]) for i,j in product(range(3),repeat=2)}


def rank(columns):
    rows = {}
    for col in columns:
        for i in range(len(col)):
            a = col[i]
            if a and i not in rows:
                rows[i] = [u*a%3 for u in col]
                break
            if a:
                col = [(u-a*v)%3 for u,v in zip(col,rows[i])]
    return len(rows)


def check(data,x,k):
    y = {}
    for line in data:
        _,a,b,p,h = line.split()
        if int(a)==x and int(b)!=x:
            point = tuple(map(int,p[:2*k]))
            assert y.setdefault(point,int(h))==int(h)
    assert len(y)==44
    left = plane(x,k,lambda i,j:(i,1-i,j,1+i-j,2-i+j,0,0,0))
    right = plane(x,k,lambda i,j:(i,2-i,j,2-j,0,0,0,0))
    assert left.isdisjoint(right)
    for flat in (left,right):
        assert Counter(y[p] for p in flat)=={1134:6,1188:2,1206:1}
    columns = []
    for e in product(range(3),repeat=2*k):
        if sum(e)<=3:
            col = [prod(c**d for c,d in zip(p,e))%3 for p in y]
            for flat in (left,right):
                assert sum(c for p,c in zip(y,col) if p in flat)%3==0
            columns.append(col)
    assert rank(columns)==42
    print('x',x,'k',k,'44 points, cubic rank 42, two independent plane sums')


path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('ghost')/'rows.txt'
for x,k in product((1,2),(3,4)):
    check(path.read_text().splitlines(),x,k)
