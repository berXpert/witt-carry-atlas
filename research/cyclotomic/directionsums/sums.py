"""Primitive direction sums for the actual E34 quotient and controlled alternatives."""

from collections import Counter
from math import gcd
from pathlib import Path
import sys

base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base))
from sublinear.directions import (
    choose,
    data,
    miller,
    orbit,
    power,
    strict,
    strict_pair,
    times,
    unit_table,
)

one = (1, 0)
zero = (0, 0)


def full_trace(X, Y, m, p):
    # Advance the two factors simultaneously under the scalar -2.
    u, v = X, Y
    a = b = 0
    for _ in range(m):
        a += u[0]
        b += u[1]
        u = times(u, v, p)
        u = times(u, u, p)
        v = times(v, v, p)
        u, v = (u[0], -u[1] % p), (v[0], -v[1] % p)
    assert u == X and v == Y
    return a % p, b % p


def check(X, Y, h, z, m, p):
    T = full_trace(X, Y, m, p)
    norm = (T[0] ** 2 + T[1] ** 2) * pow(m * m, -1, p) % p
    if z == 1 and h <= 3:
        expected = 1
    elif h == 3 * z and h >= 9 and power(Y, z // 3, p) == power(X, h // 3, p):
        expected = 9 * pow(h, -1, p) % p
    else:
        expected = 0
    twin = full_trace(X, (Y[0], -Y[1] % p), m, p)
    assert (T != zero and twin != zero) == (z == 1 and h <= 3)
    assert norm == expected
    assert (T == (m, 0)) == (h == z == 1)
    assert (T != zero) == bool(expected)
    return norm


def raw(poly, r, p, T, M):
    m = 3**r
    n = 3 * m
    x, a = strict(r)
    num, den = strict_pair(a, n)
    assert den == 0
    action = pow(num, 256 * 4 * ((-1) ** r * 17 * x * pow(256, -1, m) % m), n)
    (pred,) = [k for k in range(m) if pow(-2, k, n) == action]
    table = unit_table(p, m, T, poly)
    ell = {s * pow(4, k, n) % n: k for s in (-1, 1) for k in range(m)}
    U = C = one
    for (u, v), symbol in table.items():
        t = (u * u + v * v) % n
        R = u * pow(t, -1, m) % m
        C = times(C, power(symbol, R, p), p)
        U = times(U, power(symbol, -R * ell[t] % m, p), p)
    X = times(U, power(M, pred, p), p)
    trace = full_trace(X, C, m, p)
    assert full_trace(X, (C[0], -C[1] % p), m, p) == (m, 0)
    assert trace == (m, 0) and X == C == one
    print("actual", m, "p", p, "terms", len(table), "trace", trace)


def profiles(poly):
    for r in range(1, 7):
        m = 3**r
        p, T = choose(m, strict(r)[1])
        M = miller(T, m, p)
        assert power(M, m, p) == one and power(M, m // 3, p) != one
        if r <= 3:
            raw(poly, r, p, T, M)
        # Exhaust all pairs at small m, then all primitive first coordinates
        # normalized to 1 at larger m. Each input is a power of a Miller symbol.
        powers = [power(M, k, p) for k in range(m)]
        nonzero = saturated = count = 0
        for a in range(m) if r <= 4 else [1]:
            for b in range(m):
                h, z = m // gcd(m, a), m // gcd(m, b)
                norm = check(powers[a], powers[b], h, z, m, p)
                count += 1
                nonzero += bool(norm)
                saturated += norm == 1
        print("model", m, "pairs", count, "nonzero", nonzero, "norm-one", saturated)
        # Test exact uniformity of the differenced exponents in the
        # resonant family at all shift valuations for one representative.
        if m >= 9:
            f = [pow(-2, k, m) * (1 + 3 * k) % m for k in range(m)]
            for shift in [3**i for i in range(r)]:
                histogram = Counter((f[(i + shift) % m] - f[i]) % m for i in range(m))
                step = gcd(m, 9 * shift)
                assert histogram == Counter({k: step for k in range(0, m, step)})


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("usage: python3 -B sums.py /path/to/gp")
    profiles(orbit(data(sys.argv[1])[0]))
