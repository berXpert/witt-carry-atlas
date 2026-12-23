"""Construct the degree-512 orbit divisor over Q exactly, then its odd quotient."""

import json
import subprocess
import sys
from pathlib import Path
from flint import fmpz_poly as Z

base = Path(__file__).resolve().parents[1]
A = -1156
X = Z([0, 1])
Y2 = X**3 + A * X


class Ring:
    """Z[X] basis indexed by square roots of 2,17 and X^3+AX."""

    def __init__(self, a=0):
        if isinstance(a, Ring):
            self.c = a.c
        elif isinstance(a, list):
            self.c = a + [Z()] * (8 - len(a))
        else:
            self.c = [a if isinstance(a, Z) else Z([a])] + [Z()] * 7

    def __add__(self, y):
        return Ring([a + b for a, b in zip(self.c, Ring(y).c)])

    __radd__ = __add__

    def __neg__(self):
        return Ring([-a for a in self.c])

    def __sub__(self, y):
        return self + (-Ring(y))

    def __mul__(self, y):
        h = [Z()] * 8
        for i, a in enumerate(self.c):
            if not a:
                continue
            for j, b in enumerate(Ring(y).c):
                if not b:
                    continue
                k = i & j
                t = a * b * (2 if k & 1 else 1) * (17 if k & 2 else 1)
                h[i ^ j] += t * Y2 if k & 4 else t
        return Ring(h)

    __rmul__ = __mul__

    def conj(self, bit):
        return Ring([-a if j & bit else a for j, a in enumerate(self.c)])


def orbit(F):
    r, t, y = [Ring([Z()] * b + [Z([1])]) for b in (1, 2, 4)]
    x = Ring(X)
    u = 34 * (1 + r)
    v = 2 * t * u
    assert not any((v * v - u * u * u - A * u).c)
    m = (x + u) * (u * x + A) - 2 * y * v
    d = (x - u) * (x - u)
    f = den = Ring(1)
    assert len(F) == 65 and F[-1] == [1, 0]
    for a, b in reversed(F[:-1]):
        den *= d
        f = f * m + (a + b * t) * den
    for bit in (1, 2):
        f *= f.conj(bit)
    assert not any(c for j, c in enumerate(f.c) if j not in (0, 4))
    factor = (X**2 - 68 * X + A) ** 128
    c = f.c[0][512]

    def divide(x):
        q, r = divmod(x, factor * c)
        assert not r
        return q

    p, q = map(divide, (f.c[0], f.c[4]))
    assert p.degree() == 256 and p[256] == 1 and q.degree() == 253
    assert (int(p[255]), int(p[254]), int(q[253]), int(q[252])) == (
        -10880,
        -69101056,
        1331712,
        905564160,
    )
    for ell in (2, 17):
        assert all(int(c) % ell == 0 for c in (p - X**256).coeffs() + q.coeffs())
    # The sign of Q selects the branch with coefficient 2 at degree 7.
    assert (-2 * int(q[251])) % 3 == 2
    return p, q


def data(gp):
    src = (
        (base / "local/torsion.gp")
        .read_text()
        .replace("lift(Mod(polcoef(h,i-1,y),243))", "polcoef(h,i-1,y)")
    )
    return list(
        map(
            json.loads,
            subprocess.check_output([gp, "-fq"], input=src.encode()).splitlines(),
        )
    )


def odd_series(L, p, q):
    def reversed_polynomial(poly, k):
        row = [0] * 513
        for j, c in enumerate(poly.coeffs()):
            row[512 - 2 * j - k] = int(c) % L.mod
        return L.R(L.P(row))

    a = reversed_polynomial(p, 0)
    b = L.W(L.s) * reversed_polynomial(q, 3)
    return (a - b) / (a + b)
