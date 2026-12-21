"""Audit intermediate centered identities, including the old P^27 term."""
from fractions import Fraction
from math import comb
from subprocess import check_output
import sys

from correction import product


def row(driver, word, end):
    data = check_output([driver, word, str(end)]).splitlines()
    assert len(data) == end//2+1
    return {2*i: c[0]-48 for i, c in enumerate(data) if i and c[0] != 48}


def add(end, *terms):
    out = {}
    for sign, p in terms:
        for i, a in p.items():
            if i < end:
                out[i] = (out.get(i, 0) + sign*a) % 3
    return {i: a for i, a in out.items() if a}


def frob(p, n):
    return {i*n: a for i, a in p.items()}


def block(driver, word, m):
    # Truncate at each precision. The ordinary readouts here are all centered.
    p, u, z, x, y, d, e = [row(driver, word+'1'*l, 49*m) for l in range(7)]
    assert min(p) == m and min(u) == 2*m and min(z) >= 5*m
    w = add(49*m, (1, y), (1, product(x, x, 49*m)))
    assert min(w) == 3*min(z)
    x5 = product(frob(x, 3), product(x, x, 49*m), 49*m)
    err = add(31*m, (-1, x5), (1, d), (-1, frob(x, 3)),
              (-1, product(frob(x, 3), x, 31*m)), (1, product(y, y, 31*m)))
    assert err == add(31*m, (1, frob(p, 27)))
    delta = add(49*m, (1, e), (-1, product(d, d, 49*m)))
    old = product(frob(x, 3), err, 49*m)
    quadratic = product(frob(x, 3), product(w, w, 49*m), 49*m)
    assert delta == add(49*m, (1, frob(w, 3)), (1, product(x5, w, 49*m)),
                        (-1, old), (1, quadratic))
    assert min(old) == 45*m
    z3 = row(driver, word+'1'*8, 139*m)
    assert add(139*m, (1, z3)) == add(139*m, (1, frob(delta, 3)), (1, product(frob(x5, 3), delta, 139*m)))
    print(word, 'M', m, 'Z', min(z), 'old term', min(err), 'delta', min(delta),
          'Z after three steps', min(z3), 'sign', 1 if z3[min(z3)] == 1 else -1)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    def scalar(r, i):
        n = 3**r
        return Fraction(comb(3*n, i)-3*comb(n, i), 3*n)
    assert [(scalar(4, i)-(scalar(2, i//3) if i % 3 == 0 else 0)) % 3
            for i in range(27, 31)] == [2, 0, 0, 0]
    driver = sys.argv[1]
    assert row(driver, '111', 20) == {20: 1}
    assert row(driver, '1112', 20) == {18: 2, 20: 1}
    print('Small prefix at i=4 verified')
    for prefix, scale in [('20', 2), ('1210', 8), ('121110', 24), ('12111110', 72)]:
        block(driver, prefix, scale)
