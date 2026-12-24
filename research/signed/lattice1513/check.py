"""Exact point-lattice checks on E1513. Python standard library only."""

from fractions import Fraction
from itertools import product
from math import gcd, isqrt

N = 17*89
P = (-1088, 34680)
Q = (-1225, -31080)
ROOTS = (0, N, -N)
O = None


def cubic(x):
    return x*(x*x-N*N)


def add(S, T):
    if S is O or T is O:
        return T if S is O else S
    x, y = S
    u, v = T
    if x == u:
        if y == -v:
            return O
        assert y == v
        m = Fraction(3*x*x-N*N, 2*y)
    else:
        m = Fraction(v-y, u-x)
    z = m*m-x-u
    w = m*(x-z)-y
    assert w*w == cubic(z)
    return z, w


def multiple(S, m):
    T = O
    while m:
        if m % 2:
            T = add(T, S)
        S = add(S, S)
        m //= 2
    return T


def order(p):
    assert p > 2 and all(p % k for k in range(2, isqrt(p)+1)) and N % p
    return 1+sum((y*y-cubic(x)) % p == 0 for x, y in product(range(p), repeat=2))


def reduce_at(S, p):
    if S is O or S[0].denominator % p == 0:
        return O
    return tuple(t.numerator*pow(t.denominator, -1, p) % p for t in S)


def kummer():
    assert (order(3), order(7)) == (4, 8)
    points = ((0, 0), (N, 0), P, Q)
    classes = ((-1, -N), (N, 2), (-17, -1), (-1, -2))
    for (x, y), row in zip(points, classes):
        assert y*y == cubic(x)
        for e, c in zip(ROOTS[:2], row):
            u = x-e if x != e else 3*e*e-N*N
            assert u*c > 0 and isqrt(u*c)**2 == u*c
    # All nonempty subsets have nonsquare product in at least one coordinate.
    for mask in range(1, 16):
        a, b = 1, 1
        for i, (u, v) in enumerate(classes):
            if mask & (1 << i):
                a *= u
                b *= v
        assert any(z < 0 or isqrt(z)**2 != z for z in (a, b))
    print("torsion order 4, independent Kummer pairs", classes)


def height(S):
    x = S[0]
    return max(abs(x.numerator), N*x.denominator)


def small_index():
    hp, hq = [height(add(S, S)) for S in (P, Q)]
    assert (hp, hq) == (144408289, 3590634640609)
    assert 4*hp**3 < N**9 and 4*hq**3 < N**15
    print("H(2P), H(2Q)", hp, hq, "index squared < 20")
    for p, m, target in [(23, 8, (O, (13, 3))), (59, 20, ((28, 20), O))]:
        assert order(p) == 3*m and m % 3
        row = tuple(reduce_at(multiple(S, m), p) for S in (P, Q))
        assert row == target
        print("prime", p, "multiplier", m, "images", row)


def enumerate_box():
    plus = add(P, Q)
    minus = add(P, (Q[0], -Q[1]))
    h = max(height(add(S, S)) for S in (plus, minus))
    g = 4*N**4
    bound = 88654
    assert h == 47516902787742981160894561
    assert bound**48 <= 4*h**3*g**12 < (bound+1)**48
    top = isqrt(bound//N)
    assert top == 7
    seen = set()
    for d in range(1, top+1):
        for a in range(-bound, bound+1):
            if gcd(a, d) != 1:
                continue
            c = a*(a*a-N*N*d**4)
            if c >= 0 and isqrt(c)**2 == c:
                seen.add(Fraction(a, d*d))
    translate = add(P, (N, 0))
    assert translate[0] == Fraction(-2225, 9)
    assert len(seen) == 6 and seen == {*ROOTS, P[0], Q[0], translate[0]}
    print("H <=", bound, "d <=", top, "all x", *sorted(seen))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    kummer()
    small_index()
    enumerate_box()
