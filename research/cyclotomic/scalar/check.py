"""Exact finite checks for E_34. Only the last comparison reads 13.7 data."""

import json
from fractions import Fraction
from itertools import product
from math import gcd, isqrt
from pathlib import Path

N = 34
ROOTS = (0, N, -N)
P, Q = (-2, 48), (-16, 120)
TORSION = tuple((e, 0) for e in ROOTS)


def cubic(x):
    return x * (x * x - N**2)


def derivative(x):
    return 3 * x * x - N**2


def valuation(n, p):
    assert n != 0
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


def local_factors():
    assert 64 * N**6 == 2**12 * 17**6
    # A scale of valuation one would require all three congruences.
    assert not any(
        (3 * r - s**2) % 4 == t % 4 == (derivative(r) - 2 * s * t) % 16 == 0
        for r, s, t in product(range(16), repeat=3)
    )
    sizes = [1 + sum((y*y - cubic(x)) % p == 0
                     for x, y in product(range(p), repeat=2)) for p in (3, 7)]
    torsion = 1 + len(TORSION)
    assert sizes == [4, 8] and sizes[0] == torsion and sizes[1] % 3 != 0
    assert len(set(ROOTS)) == 3 and all(cubic(e) == 0 for e in ROOTS)
    factors = []
    for p in (2, 17):
        assert all(e % p == 0 for e in ROOTS)
        thresholds = [p**valuation(derivative(e), p) for e in ROOTS]
        hits = [0, 0, 0]
        for x in range(0, max(thresholds), p):
            for i, e in enumerate(ROOTS):
                if (x - e) % thresholds[i] == 0:
                    hits[i] += 1
                    break
            else:
                # No root reached its threshold, so valuations are fixed.
                assert valuation(cubic(x), p) % 2 == 1
        assert all(hits)
        factors.append(1 + len(hits))
    assert factors == [4, 4]
    components = 2  # Three distinct real roots
    k = Fraction(components * factors[0] * factors[1], torsion**2)
    assert k == 2
    print("torsion", torsion, "c2 c17", *factors, "real components", components,
          "least-period prefactor", k)
    return int(k)


CLASSES = (1, 2, 17, 34, -1, -2, -17, -34)


def squareclass(x):
    candidates = [a for a in CLASSES if x*a > 0 and isqrt(x*a)**2 == x*a]
    assert len(candidates) == 1
    return candidates[0]


def kummer(point):
    x, y = point
    assert y*y == cubic(x)
    return tuple(squareclass(x - e if x != e else derivative(e)) for e in ROOTS)


def possible(triple, m):
    # Modulo a power of 2, X-e_i Z^2 = b_i U_i^2, with X or Z odd.
    images = [{b*u*u % m for u in range(m)} for b in triple]
    return any(
        (x % 2 or z % 2) and
        all((x - e*z*z) % m in residues for e, residues in zip(ROOTS, images))
        for x, z in product(range(m), repeat=2)
    )


def descent():
    real = {(a, b, squareclass(a*b)) for a, b in product(CLASSES, repeat=2)
            if a*b > 0}
    mod4, mod8 = [{t for t in real if possible(t, m)} for m in (4, 8)]
    generated = {(1, 1, 1)}
    for point in (*TORSION[:2], P, Q):
        image = kummer(point)
        generated |= {tuple(squareclass(a*b) for a, b in zip(t, image))
                      for t in generated}
    assert (len(real), len(mod4), len(mod8)) == (32, 28, 16)
    assert mod8 == generated
    print("2-descent after real, mod 4, mod 8, generated",
          len(real), len(mod4), len(mod8), len(generated))


def add_distinct_x(point, other):
    x, y = point
    u, v = other
    slope = Fraction(v - y, u - x)
    z = slope**2 - x - u
    w = slope * (x - z) - y
    assert w*w == cubic(z)
    return z, w


def height(x):
    return max(abs(x.numerator), N*x.denominator)


def basis():
    plus = add_distinct_x(P, Q)
    minus = add_distinct_x(P, (Q[0], -Q[1]))
    h = max(height(plus[0]), height(minus[0]))
    g = 2**6 * 17**4
    bound = 1340
    assert h == 2178 and bound**12 <= 4*h**3*g**4 < (bound+1)**12
    found = set()
    for d in range(1, isqrt(bound // N) + 1):
        for a in range(-bound, bound + 1):
            if gcd(a, d) != 1:
                continue
            c = a*(a*a - N**2*d**4)
            if c >= 0 and isqrt(c)**2 == c:
                found.add(Fraction(a, d*d))
    known = set(ROOTS)
    for point in (P, Q, plus, minus):
        known.add(point[0])
        known.update(add_distinct_x(point, t)[0] for t in TORSION)
    assert len(found) == 13 and found == {x for x in known if height(x) <= bound}
    print("basis enumeration H <=", bound, "all", len(found), "affine x in subgroup")


def compare(k):
    arithmetic, analytic = json.loads(
        (Path(__file__).parent.parent / "regulators" / "pari.json").read_text()
    )
    reg = arithmetic[-1]
    modulus = 3**10
    assert len(reg) == len(analytic) == 2
    assert reg[0] % 3 != 0 and valuation(reg[1], 3) == 1
    u = analytic[0] * pow(reg[0], -1, modulus) % modulus
    assert u == k and all((a - k*r) % modulus == 0 for a, r in zip(analytic, reg))
    assert all((a * pow(2, -1, modulus) - r) % modulus == 0
               for a, r in zip(analytic, reg))
    alt = (2*modulus - 1)**2
    assert all((j*j - 1) % modulus for j in range(3, 2*modulus - 1, 2))
    assert (alt - 1) % modulus == 0 and (alt - 1) % (3*modulus) != 0
    lifts = {2*(1 + 2*j*modulus)**2 % (3*modulus) for j in range(3)}
    assert lifts == {2 + j*modulus for j in range(3)}
    print("scalar mod", modulus, u, "full-period scalar", u//2)
    print("first compatible odd square > 1 under exact BSD", alt)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable verification")
    prefactor = local_factors()
    descent()
    basis()
    compare(prefactor)
