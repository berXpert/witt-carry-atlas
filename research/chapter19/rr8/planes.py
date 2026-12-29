"""Cubic dual restricted to the six RR8 targets. Input from image/check.py."""
from collections import defaultdict
from itertools import combinations_with_replacement, product
from math import prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

DEPTHS = (32805,32808,32814,32832,32856)
F = range(3)
units = (1,2)


def targets(h,l):
    return tuple(int(h==t) for t in DEPTHS)+(l,)


def evaluate(p):
    x,s = p[0],p[15]
    m,n = p[4],p[19]
    u,v,w = p[14],p[29],p[20]
    r,d = x*s%3,(x*v-s*u)%3
    assert x in units and s in units
    assert p[1] in (0,3-x) and p[3] in (0,x)
    i8,i14 = -x*p[1]%3,x*p[3]%3
    assert i8+i14<=1
    g = 1-i8-i14
    assert (m,n)==(g*x,g*s)
    if not g:
        assert not w
    if w:
        assert d in (0,r)
    # On each sign sector g is affine. All six degrees are at most 3.
    i5 = w*w
    i32 = g*d*d-i5*r*d
    i56 = g-i5-i32
    l = i8+i14+g*d-r*i56-i5*d-x*w
    return tuple(t%3 for t in (i5,i8,i14,i32,i56,l)),(x,s,g,w,d)


def weighted(points,weights):
    # Actual 30-coordinate observations, including all sparse slots.
    assert len(set(points))==len(points)
    cols = list(zip(*points))
    for k in range(4):
        for mon in combinations_with_replacement(sorted(set(cols)),k):
            assert sum(c*prod(z[i] for z in mon) for i,c in enumerate(weights))%3==0
    return tuple(sum(c*b for c,b in zip(weights,col))%3
                 for col in zip(*(evaluate(p)[0] for p in points)))


def main(path):
    deep = {}
    projections = defaultdict(set)
    for line in Path(path).read_text().splitlines():
        raw,h,l,count = line.split()
        p = tuple(map(int,raw))
        assert len(p)==30 and int(count)>0
        t,(x,s,g,w,d) = evaluate(p)
        assert t==targets(int(h),int(l))
        if g:
            projections[x,s].add((w,d))
        if g and not w:
            key = x,s,p[14],p[29]
            assert deep.setdefault(key,p)==p
    assert len(deep)==36
    for x,s in product(units,repeat=2):
        image = projections[x,s]
        assert (1,-x*s%3) not in image
        print('sector',x,s,'mixed (w,d)',sorted(image))
    first = list(product(units,repeat=4))
    second = list(product(units,units,F,(0,)))
    a = weighted([deep[k] for k in first],[prod(k)%3 for k in first])
    b = weighted([deep[k] for k in second],[x*s%3 for x,s,u,v in second])
    assert a==(0,0,0,1,2,0) and b==(0,0,0,0,0,2)
    print('signed rows on I05 I08 I14 I32 I56 L')
    print(*a)
    print(*b)
    print('restricted cubic defect: fixed 0, pooled 2; plane ranks both 0')


if __name__=='__main__':
    main(sys.argv[1])
