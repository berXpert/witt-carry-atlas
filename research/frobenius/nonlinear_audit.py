"""Check the Pascal coefficients and nonlinear terms against centered integer ghosts."""
import argparse
from fractions import Fraction
from math import comb
from pathlib import Path

from signed_audit import discrepancy, predicted, read, run


def add(*polys):
    out = {}
    for poly in polys:
        for key, c in poly.items():
            out[key] = (out.get(key, 0) + c) % 3
    return {key: c for key, c in out.items() if c}


def scale(poly, sign):
    return {key: sign*c % 3 for key, c in poly.items()}


def expansion():
    """Two updates in F3[x,v] at weights 2 and 5, strictly below 50."""
    def power(poly, n):
        out = {(0, 0): 1}
        for _ in range(n):
            terms = {}
            for (a, b), c in out.items():
                for (i, j), d in poly.items():
                    key = a+i, b+j
                    if 2*key[0]+5*key[1] < 50:
                        terms[key] = (terms.get(key, 0) + c*d) % 3
            out = {p: c for p, c in terms.items() if c}
        return out

    def odd(x, y):
        return add(power(x, 3), scale(power(x, 4), -1), power(y, 2), power(x, 5))

    def even(y, p):
        return add(power(y, 3), scale(power(y, 4), -1), power(p, 2))

    x = {(1, 0): 1}
    y = {(2, 0): 1, (0, 1): 1}
    p = add(odd(x, y), {(6, 0): 2, (4, 1): 2})
    q = add(even(y, p), {(9, 0): 1})
    t = odd(p, q)
    # The third-rate proof also needs x_(k+2) through weight 30.
    assert {(a, b): c for (a, b), c in t.items() if 2*a+5*b < 31} == {
        (9, 0): 1, (11, 1): 2, (9, 2): 1, (12, 1): 2,
        (0, 6): 2, (5, 4): 2, (10, 2): 2, (15, 0): 2,
    }
    assert even(q, t) == {
        (20, 1): 1, (15, 3): 1, (0, 9): 1,
        (18, 2): 2, (21, 1): 1, (14, 4): 1,
        (19, 2): 1, (24, 0): 1, (12, 5): 2, (22, 1): 1,
    }
    print('Weighted expansion below 50: ten monomials')


def scalar_checks():
    def d(j, n):
        q = 3**j
        return (-1)**(n+1)*(Fraction(comb(3*q, n), 3*q)-Fraction(comb(q, n), q))

    def delta(j, n):
        return d(j+2, n) - (d(j, n//3) if n % 3 == 0 else 0)

    def zero_mod_3(x):
        return x.numerator % 3 == 0

    assert zero_mod_3(delta(0, 9)+Fraction(1, 3))
    assert zero_mod_3(delta(2, 27)+1)
    assert all(zero_mod_3(delta(2, n)) for n in range(28, 32))
    assert -d(1, 6) == Fraction(28, 3)
    print('Divided coefficients and scalar gaps passed')


def shift(f, step=1, offset=0):
    return {offset+step*h: c for h, c in f.items()}


def product(stop, *polys):
    """Ordinary convolution modulo three, including both cross terms."""
    out = {0: 1}
    for poly in polys:
        items = sorted(poly.items())
        temp = {}
        for i, a in out.items():
            for j, b in items:
                if i+j >= stop:
                    break
                temp[i+j] = (temp.get(i+j, 0) + a*b) % 3
        out = {i: c for i, c in temp.items() if c}
    return out


def pascal(j, q):
    return {q-q//3**n: comb(j+1, n) % 3 for n in range(j+2) if comb(j+1, n) % 3}


def check(driver, k, cache=None):
    def rows(name, word, cap):
        if cache is None:
            return read(run(driver, word, cap), cap)
        data = (cache / name).read_bytes().splitlines()
        assert len(data) > cap//2
        return read(b'\n'.join(data[:cap//2+1]), cap)

    q = 3**k
    j = (k-2)//3
    e = 3**(j+2)
    stop = 15*q
    # First omitted input degree 5q maps to 15q under the cube.
    prefix = '1'*(2*k)
    raw = rows(f'x{k}', prefix, 6*q-1)
    assert raw[0][0] == 49
    a = {2*i-2*q: (48-r[0]) % 3 for i, r in enumerate(raw) if i and r[0] != 48}
    assert {i: c for i, c in a.items() if i < q} == pascal(j, q)
    u = discrepancy(rows(f'u{k}', prefix+'2', 14*q-1), k)
    v = discrepancy(rows(f'u{k+3}', prefix+'1111112', 243*q+stop-1), k+3)
    assert min(u) == e and u[e] == 1 and min(v) == 3*e
    a3, a9, a27 = (shift(a, n) for n in (3, 9, 27))
    u3, u9 = shift(u, 3), shift(u, 9)
    def term(m, *fs):
        return shift(product(stop-m*q, *fs), offset=m*q)

    def first(model):
        diff = add(v, scale(model, -1))
        return (min(diff), diff[min(diff)]) if diff else None

    linear = predicted(u, stop)
    old = add(linear, term(3, u3, u3))
    full = add(linear, term(3, u3, u3, a3, a3, a9, a27))
    cubic = add(full, scale(term(6, u3, a3, a27, a27), -1))
    quartic = add(cubic, scale(term(9, u9, u3), -1))
    final = add(quartic, term(12, u9, a3, a3, a27), scale(term(12, u9, u3, u3, a3, a3), -1))
    errors = [first(f) for f in (old, full, cubic, quartic, final)]
    if j:
        n = 1
        while (j+1) % (3*n) == 0:
            n *= 3
        assert errors == [(6*q-3*q//3**n+6*e, (-(j+1)//n) % 3),
                          (6*q+3*e, 2), (9*q+12*e, 2), (12*q+9*e, 1), None]
    else:
        assert errors == [(81, 2), (81, 2), None, None, None]
    print(f'{k}->{k+3}: {stop} shifts, {len(v)} nonzeros, first errors {errors}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('driver')
    parser.add_argument('--through', type=int, choices=(5, 8, 11), default=11)
    parser.add_argument('--cache', type=Path, help='Read existing raw xK and uK files')
    args = parser.parse_args()
    scalar_checks()
    expansion()
    for k in range(2, args.through, 3):
        check(args.driver, k, args.cache)
