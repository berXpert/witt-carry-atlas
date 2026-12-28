"""Balanced loops. Lists are in application order, negative codes denote inverses."""
from itertools import product
import sys
sys.path[:0] = ['k4','k5']
from future import update
from probes import check


def inverse(w):
    return [-i for i in reversed(w)]


Q = [-11,12]
P = [11]+inverse(Q)
K = P+[21]+inverse(Q)


def loop(d,kind):
    if d==1:
        return {'E':Q,'F':K}[kind]
    if d%2:
        i = min(range(2,d,2),key=lambda i:abs(d-2*i))
        a,b = loop(i,'H'),loop(d-i,kind)
    else:
        i = min(range(1,d,2),key=lambda i:abs(d-2*i))
        a,b = loop(i,'E'),loop(d-i,'F')
    return a+b+inverse(a)+inverse(b)


def positive(w,m):
    n = 1
    while n<=m:
        n *= 3
    return [abs(i) for i in w for _ in range(1 if i>0 else 3*n-1)]


def test(m):
    points = list(product(range(3),repeat=m+1))
    steps = {i:{r:update(r,*divmod(i,10)) for r in points} for i in (11,12,21,22)}
    for d in range(1,m+1):
        w = positive(loop(d,'E' if d%2 else 'H'),m)
        delta = {}
        for r in points:
            y = r
            for i in w:
                y = steps[i][y]
            assert y[:d]==r[:d]
            if r[0]==0:
                assert y==r
            else:
                a = (y[d]-r[d])%3
                assert a and delta.setdefault(r[0],a)==a
        print('width',m,'degree',d,'positive length',len(w),'shifts',delta)
    check(m)


if __name__=='__main__':
    for m in range(1,5):
        test(m)
