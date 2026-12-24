"""Finite checks of the cusp construction and T_3 argument at level 32."""
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "cyclotomic" / "vela"))
from symbols import path, solve


def order(a, m):
    assert gcd(a, m) == 1
    v = a % m
    for i in range(1, m + 1):
        if v == 1:
            return i
        v = v * a % m
    raise AssertionError("invalid modulus")


def matmul(g, h):
    a, b, c, d = g
    u, v, w, z = h
    return (a*u + b*w, a*v + b*z, c*u + d*w, c*v + d*z)


def transform(g, n, m):
    a, b, c, d = g
    return (a*n + b*m, c*n + d*m)


def gamma(c, d):
    a = pow(d, -1, c)
    return a, (a*d - 1)//c, c, d


def hecke(g, level, symbol):
    reps = [(3, 0, 0, 1)] + [(1, j, 0, 3) for j in range(3)]
    terms = []
    images = []
    for h in reps:
        hg = matmul(h, g)
        choices = []
        for a, b, c, d in reps:
            numerator = matmul(hg, (d, -b, -c, a))
            if all(v % 3 == 0 for v in numerator):
                choices.append(((a, b, c, d), tuple(v//3 for v in numerator)))
        ((h1, g1),) = choices
        a, b, c, d = g1
        assert a*d - b*c == 1 and c % level == 0 and matmul(g1, h1) == hg
        terms.append(g1)
        images.append(h1)
    assert set(images) == set(reps)
    assert prod(d for _, _, _, d in terms) % level == pow(g[3], 4, level)
    assert sum(symbol(a, c) for a, _, c, _ in terms) == 0


def main():
    N, t = 32, 3335359
    assert all(t % d for d in range(2, isqrt(t)+1))
    assert t % (N*5*7) == N*5*7 - 1 and t % 4 == 3
    L = lcm(*(order(9, b) for b in (N, 5, 7)))
    assert L == 12
    for r in (5, 7):
        assert (pow(9, L, r*r)-1) % r == 0 and pow(9, L, r*r) != 1
    indices = [order(r, t) for r in (5, 7)]
    assert lcm(*indices) == (t-1)//2 and max(indices) < (t-1)//2
    assert lcm(2, *indices) == t-1
    print("auxiliary prime, orders of 5 and 7, signed subgroup size", t, indices, t-1)

    table = solve()

    def symbol(a, b):
        if b < 0:
            a, b = -a, -b
        return sum(table[i] for i in path(a, b))

    count = 0
    for c in range(1, 13):
        for d in range(1, 65):
            if gcd(c*N, d) == 1:
                hecke(gamma(c*N, d), N, symbol)
                count += 1
    print("T3 cosets, diamond products and period sums checked", count)
    R, j = 5**2 * 7**2, 96
    assert j % L == 0 and (9**j+t) % (N*R) == 0
    for k in (2, 3):
        g = gamma(N*3**k*R, t)
        a = -(9**j+t)//(N*R)
        x, y = transform(g, a, 3**k)
        assert a % 3 and x % 3 and y == -(3**(k+2*j))
        pair = symbol(a, 3**k), symbol(x, y)
        period = symbol(g[0], g[2])
        assert pair[1] - pair[0] == period and period % 3
        print("denominator exponents, endpoint symbols, period", (k, k+2*j), pair, period)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable Python assertions")
    main()
