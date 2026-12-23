"""Exact ternary cyclotomic extraction from low-to-high rational coefficients.

Use R modulo the full product and assume F in T^r Z_3[[T]]. A short
coefficient list denotes a polynomial padded with zeros, not unknowns.
"""
from fractions import Fraction
from math import comb


def residue(a, modulus):
    """Return the canonical residue of a rational with 3-adic unit denominator."""
    a = Fraction(a)
    if a.denominator % 3 == 0:
        raise ValueError(f"{a} is not 3-integral")
    return (a.numerator * pow(a.denominator, -1, modulus)) % modulus


def factor(n, r):
    """Coefficients through T^r inclusive of Phi_(3^n)(1+T)."""
    if n < 1 or r < 0:
        raise ValueError("need positive n and nonnegative r")
    q = 3 ** (n-1)
    return [int(i == 0) + comb(q, i) + comb(2*q, i) for i in range(r+1)]


def product(levels, r):
    if not levels or len(set(levels)) != len(levels):
        raise ValueError("use nonempty distinct levels")
    d = [1] + [0]*r
    for n in levels:
        c = factor(n, r)
        d = [sum(c[i] * d[j-i] for i in range(j+1)) for j in range(r+1)]
    return d


def jet(levels, r, rep):
    """Return 3^m R/D through degree r, checking lower-jet compatibility."""
    d = product(levels, r)
    out = []
    for j in range(r+1):
        x = Fraction(rep[j]) if j < len(rep) else Fraction(0)
        residue(x, 3)
        y = x - sum(d[i]*out[j-i] for i in range(1, j+1)) / Fraction(d[0])
        if j < r and residue(y, d[0]):
            raise ValueError(f"lower coefficient {j} incompatible with T^{r}")
        out.append(y)
    return out


def recover(levels, r, rep):
    return residue(jet(levels, r, rep)[r], 3**len(levels))


def quadratic(levels, rep):
    """Independent closed formula."""
    product(levels, 0)
    d = 3**len(levels)
    a, b, c = (list(map(Fraction, rep[:3])) + [Fraction(0)]*3)[:3]
    if residue(a, d) or residue(b, d):
        raise ValueError("lower coefficients incompatible with T^2")
    return residue(c - (a/3 if 1 in levels else 0), d)


def extend(levels, n, r, rep, delta):
    """Use R_next = R + D*delta, with delta given or recovered by division.

    Return (new trit, new residue). The r=e boundary correction is included.
    """
    if n in levels or n < 1:
        raise ValueError("need a new positive level")
    d = 3**len(levels)
    v = jet(levels, r, rep)
    old = residue(v[r], d)
    w = [a/d + (Fraction(delta[i]) if i < len(delta) else 0)
         for i, a in enumerate(v)]
    # Below r, w = C * (R_next / (D*C)). Check divisibility before extraction.
    c = factor(n, r)
    b = []
    for j in range(r):
        t = (w[j] - sum(c[i]*b[j-i] for i in range(1, j+1))) / 3
        residue(t, 3)
        b.append(t)
    e = 2*3**(n-1)
    correction = b[r-e] if r >= e else 0
    digit = residue(w[r] - Fraction(old, d) - correction, 3)
    return digit, old + d*digit
