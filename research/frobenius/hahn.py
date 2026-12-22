"""Exact degree-15 Hahn obstruction. Requires NumPy and the centered ghost driver."""
from functools import cache
from fractions import Fraction as R
from itertools import product
import sys

import numpy as np

from signed_audit import read, run


# Powers of T^(1/2) in the coefficient ring, and A^a V^v in the Hahn extension.
N = 301
BASIS = tuple(product(range(3), repeat=2))
# Each reduction rule has entries (A exponent, V exponent, half-index, real, imag).
A3 = [(0, 0, 4, 1, 0), (1, 0, 4, -1, 0)]
V3 = [(0, 0, 8, -1, 0), (1, 0, 8, -1, 0), (2, 0, 8, 1, 0),
      (1, 0, 10, -1, -1), (0, 0, 10, 0, -1), (0, 1, 8, 1, 0)]


@cache
def reduce_basis(a, v):
    if max(a, v) < 3:
        return [(a, v, 0, 1, 0)]
    rules = A3 if a >= 3 else V3
    out = {}
    for i, j, k, r, s in rules:
        for x, y, t, u, w in reduce_basis(a+i-3*(a >= 3), v+j-3*(a < 3)):
            pair = out.setdefault((x, y, k+t), [0, 0])
            pair[0] += r*u-s*w
            pair[1] += r*w+s*u
    return [(*key, r % 3, s % 3) for key, (r, s) in out.items() if r % 3 or s % 3]


@cache
def half(a, v, k):
    """Actual [T^(k/2)] A^a V^v by cubing, using strict upper support bounds."""
    if not a and not v:
        return int(k == 0), 0
    if 3*k < 4*a+8*v or k >= 2*a+4*v:
        return 0, 0
    real = imag = 0
    for x, y, t, r, s in reduce_basis(3*a, 3*v):
        u, w = half(x, y, 3*k-t)
        real += r*u-s*w
        imag += r*w+s*u
    return real % 3, -imag % 3  # inverse cube in F9


def zero():
    return np.zeros((9, 2, N), dtype=np.int64)


def term(t, a=0, v=0, r=1, s=0):
    f = zero()
    f[BASIS.index((a, v)), :, t] = r % 3, s % 3
    return f


ONE = term(0)


def add_reduced(f, rules, re, im):
    for a, v, t, r, s in rules:
        z = f[BASIS.index((a, v))]
        if r:
            z[0, t:] += r*re[:N-t]
            z[1, t:] += r*im[:N-t]
        if s:
            z[0, t:] -= s*im[:N-t]
            z[1, t:] += s*re[:N-t]


def packed(x):
    # Each slot of a convolution is at most 4*N < 2^16.
    return int.from_bytes(x.astype('<u2').tobytes(), 'little')


def unpack(n):
    return np.frombuffer(n.to_bytes(4*N, 'little'), dtype='<u2', count=N).astype(np.int64)


def mul(f, g):
    def parts(z):
        return [(*BASIS[i], packed(z[i, 0]), packed(z[i, 1]))
                for i in np.flatnonzero(z.any(axis=(1, 2)))]
    result = zero()
    pairs = parts(g)
    for a, v, r, s in parts(f):
        for b, w, x, y in pairs:
            add_reduced(result, reduce_basis(a+b, v+w),
                        unpack(r*x)-unpack(s*y), unpack(r*y)+unpack(s*x))
    return result % 3


def cube(f):
    result = zero()
    for i, (a, v) in enumerate(BASIS):
        expanded = np.zeros((2, N), dtype=np.int64)
        expanded[:, ::3] = f[i, :, :(N+2)//3]
        add_reduced(result, reduce_basis(3*a, 3*v), expanded[0], -expanded[1])
    return result % 3


def power(f, m):
    if m == 0:
        return ONE
    if m == 1:
        return f
    z = power(cube(f), m//3)
    for _ in range(m % 3):
        z = mul(z, f)
    return z


def lower(f):
    return min([R(int(k), 2)+R(2*a+4*v, 3)
                for i, (a, v) in enumerate(BASIS)
                for k in np.flatnonzero(f[i].any(axis=0))[:1]]+[R(N, 2)])


def coefficient(f, k):
    re = im = 0
    for i, (a, v) in enumerate(BASIS):
        for t in range(13):
            r, s = half(a, v, t)
            x, y = f[i, :, k-t]
            re += r*x-s*y
            im += r*y+s*x
    return int(re % 3), int(im % 3)


def inputs(driver, j=2):
    # Invert the signed step one coefficient at a time, through the requested degree.
    def seed(word, base, unit, sign, cap_degree=15):
        cap = base+cap_degree*unit
        rows = read(run(driver, word, cap), cap)
        f = {R(2*i-base, unit): row[2]-48 for i, row in enumerate(rows) if row[2] != 48}
        assert min(f) == 1
        for _ in range(j):
            result = {}
            for k in sorted({x*d for x in f for d in (1, 3, 9, 27, 81) if x*d <= cap_degree}):
                c = (f.get(k, 0)-sign*result.get(k/3, 0)-result.get(k/9, 0)) % 3
                if c:
                    result[k] = c
            f = result
        return f
    l = 3**j
    w = seed('1'*(6*j+4)+'2', 81*l**3, 9*l, -1, 123 if j == 3 else 15)
    if j == 3:
        first = {}
        for r in sorted(w):
            first.setdefault(r.denominator, r)
        assert first == {1:R(1), 3:R(5,3), 9:R(19,9), 27:R(289,27), 81:R(6931,81)}
        assert w[R(6931,81)] == 1
        print('First exponents by denominator through degree 123:', *first.values())
        w = {r:c for r,c in w.items() if r <= 15}
    y = seed('20'+'1'*(6*j+2)+'2', 30*l**3, 4*l, 1)
    assert {r:c for r, c in w.items() if r < 3} == {1:1, R(5,3):1, R(19,9):1}
    assert {r:c for r, c in y.items() if r < R(5,2)} == {1:2, 2:2}
    f, g = {}, {}
    for r, c in w.items():
        den = 27 if r.denominator == 27 else 9
        h = int(den*r)
        assert den*r == h and h % 2 == 1
        (g if den == 27 else f)[h] = c*(-1)**((h-den)//2) % 3
    assert min(g) == 289 and g[289] == 1
    target = zero()
    for r, c in y.items():
        assert (18*r).denominator == 1
        target += term(int(18*r)-18, r=-c)
    return f, g, target


def evaluate(u, terms, base, target=None):
    """Evaluate the value and derivative, with any negative shifts cleared first."""
    pad = 20 if target is not None else 0
    val, deriv = zero(), zero()
    if target is not None:
        val -= target
    z = (ONE+u) % 3
    table = [(ONE, z, mul(z, z))]
    for _ in range(5):
        table.append((ONE, cube(table[-1][1]), cube(table[-1][2])))

    def pow_z(h):
        result = None
        for row in table:
            h, digit = divmod(h, 3)
            if digit:
                result = row[digit] if result is None else mul(result, row[digit])
        assert h == 0
        return ONE if result is None else result

    for h, c in terms.items():
        k = 2*(h-base)+pad
        if k >= N:
            continue
        val[:, :, k:] += c*pow_z(h)[:, :, :N-k]
        if h % 3:
            deriv[:, :, k:] += (c*h % 3)*pow_z(h-1)[:, :, :N-k]
    for x in (val, deriv):
        x %= 3
        assert not x[:, :, :pad].any()
        if pad:
            x[:, :, :-pad] = x[:, :, pad:].copy()
            x[:, :, -pad:] = 0
    return val, deriv


def solve(d, f, g, target):
    u = (term(0, a=1)+term(2, r=-1, s=1)+term(0, v=1)+term(4, r=d, s=-1)) % 3
    orders = []
    for _ in range(10):
        value, a = evaluate(u, f, 19, target)
        assert lower((a+ONE) % 3) >= 6
        orders.append(min(lower(value), 140))
        if orders[-1] > 116:
            break
        assert orders[-1] > 2
        u = (u+mul(value, power((-a) % 3, 728))) % 3
    assert orders[-1] > 116
    value, b = evaluate(u, g, 289)
    assert lower((b-ONE) % 3) >= 6 and lower((value-ONE) % 3) > 0
    w = mul((-a) % 3, power(b, 728))
    root = power(w, 365)
    assert lower((mul(mul(root, root), b)+a) % 3) > 116
    force = mul(value, cube(root))
    residue = coefficient(force, 232)
    print('d =', d, '- i, Newton lower bounds', *orders, 'residue', residue, flush=True)
    return residue


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    data = inputs(sys.argv[1])
    print('k=8. Real terms split by denominator:', len(data[0]), len(data[1]))
    if '--long' in sys.argv:
        other = inputs(sys.argv[1], 3)
        assert data[:2] == other[:2] and np.array_equal(data[2], other[2])
        print('k=11 gives identical seed coefficients through 15')
    print('Basis half-grid contacts',
          [(a, v, k, half(a, v, k)) for a, v in BASIS for k in range(13) if half(a, v, k) != (0,0)])
    assert [solve(d, *data) for d in range(3)] == [(1, 0), (1, 0), (2, 0)]
    print('Other three branches follow by coefficient conjugation.')
