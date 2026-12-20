"""Verify the scalar windows, near-boundary family and the 1022 continuations."""
from collections import Counter
from itertools import product as words
from subprocess import Popen, PIPE
import sys
from fifth_coordinate import accelerated, order, sub, frobenius
from scalar_windows import psi
from six_seven import product
from fractions import Fraction


def windows():
    for j, stop, expected in [
        (2, 11, {9: Fraction(-1, 3), 10: 1, 11: -1}),
        (3, 17, {}), (4, 23, {})
    ]:
        for i in range(1, stop+1):
            assert (psi(-1,j,i)-expected.get(i,0)).numerator % 3 == 0


def add(a,b):
    return [(x+y)%3 for x,y in zip(a,b)]


def family(proc):
    for j in range(10):
        w = '2'+'02'*j
        x = 2**(j+1)
        a,b,c,d = accelerated(proc,w,9*x,4)
        assert order(a) == x and a[x] == 1 and order(b) == 2*x
        z = add(add(b,product(a,a)),frobenius(a))
        assert order(z) == 4*x-3 and z[4*x-3] == 2
        if j:
            assert order(add(sub(c,frobenius(a)),product(product(a,a),frobenius(a)))) >= 6*x
            assert order(sub(d,frobenius(b))) >= 9*x
        u,v = accelerated(proc,w+'111',9*x,2)
        assert (order(u),order(v)) == (9*x-3,9*x)
        assert u[9*x-3] == (2 if j else 1) and v[9*x] == 1
        print(w+'111', x, order(u),order(v))


def continuations(proc):
    r = accelerated(proc, '1022',486,7)
    for j, degree, maximum in ((3,54,36),(6,486,279)):
        delta = sub(r[j],frobenius(r[j-2]))
        assert order(delta) == degree and delta[degree] == 2
        coeffs, orders = Counter(), Counter()
        for tail in words('012', repeat=j):
            a, = accelerated(proc,'1022'+''.join(tail),degree,1)
            coeffs[a[degree]] += 1
            orders[order(a)] += 1
        assert max(orders) == maximum
        print('1022',j,degree,maximum,dict(sorted(coeffs.items())))
        if j == 3:
            assert orders == {12:3,24:12,36:12}


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Assertions required")
    windows()
    with Popen([sys.argv[1]],stdin=PIPE,stdout=PIPE,text=True) as proc:
        family(proc)
        continuations(proc)
