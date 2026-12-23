"""Two independent Miller tests at one split prime, with no 3-adic field arithmetic."""

from pathlib import Path
from math import isqrt
import sys
import subprocess
import json

from flint import nmod_poly

base = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(base / "robertnorm"), str(base)]
from orbit import orbit, data
from divided.point import height, residue, log_unit, add as rational_add, P, Q

p = 19131877
i = 4374
p0 = (p - 2, 48)
q0 = (p - 16, 120)
R = (34, 0)


def add(U, V):
    if U is None:
        return V
    if V is None:
        return U
    x, y = U
    w, z = V
    if x == w and (y + z) % p == 0:
        return None
    slope = (
        (3 * x * x - 1156) * pow(2 * y, -1, p)
        if U == V
        else (y - z) * pow(x - w, -1, p)
    ) % p
    t = (slope * slope - x - w) % p
    return t, (slope * (x - t) - y) % p


def mul(n, U):
    Z = None
    for b in bin(n)[2:]:
        Z = add(Z, Z)
        if b == "1":
            Z = add(Z, U)
    return Z


def cm(U):
    x, y = U
    return -x % p, i * y % p


def miller(B, D, m):
    """Compute the m-th residue symbol of f_{m,B} at [D+R]-[R]."""
    W = add(D, R)
    assert mul(2187, W) is not None

    def line(U, V):
        L = add(U, V)
        x, y = U
        w, z = V

        def value(Z):
            t, u = Z
            if L is None:
                return (t - x) % p
            a, b = (2 * y, 3 * x * x - 1156) if U == V else (w - x, z - y)
            return (a * (u - y) - b * (t - x)) * pow(t - L[0], -1, p) % p

        return L, value(W) * pow(value(R), -1, p) % p

    U = B
    f = 1
    for b in bin(m)[3:]:
        U, l = line(U, U)
        f = f * f * l % p
        if b == "1":
            U, l = line(U, B)
            f = f * l % p
    assert U is None and f
    return pow(f, (p - 1) // m, p)


def unit(T, m, h):
    """Return the symbols for the T and iT products by one pass over ± pairs."""
    N = 3 * m
    assert mul(N, T) is None and mul(m, T) is not None
    IT = cm(T)
    weights = {}
    for j in range(m):
        n = pow(4, j, N)
        for norm in (n, N - n):
            weights[norm] = (-2 * j * pow(norm, -1, m)) % m
    assert len(weights) == 2 * m

    def multiples(V):
        arr = [None]
        for _ in range(N - 1):
            arr.append(add(arr[-1], V))
        return arr

    real, imag = multiples(T), multiples(IT)
    a, b = h
    f = g = 1
    count = 0
    for u in range(N // 2 + 1):
        for v in range(N if u else N // 2 + 1):
            if u % 3 == v % 3 == 0:
                continue
            c = weights[(u * u + v * v) % N]
            count += 1
            if c == 0:
                continue
            x, y = add(real[u], imag[v])
            A, B = int(a(x)), y * int(b(x)) % p
            assert (A + B) % p and (A - B) % p
            t = (A + B) * pow(A - B, -1, p) % p
            f = f * pow(t, c * u % m, p) % p
            g = g * pow(t, c * v % m, p) % p
    assert count == 4 * m * m
    return tuple(pow(t, (p - 1) // m, p) for t in (f, g))


def predict(r):
    m = 3**r
    (x, a), (y, b), (_, d) = (height(U, r) for U in (P, Q, rational_add(P, Q)))
    h = (d - a - b) * pow(2, -1, m) % m
    lam = residue(log_unit(4, r + 1) / 3, m)
    scale = (-1) ** r * 544 * pow(lam, -1, m)
    A, C = scale * (b * x - h * y) % m, scale * (a * y - h * x) % m
    return A, C, (A + C * y * pow(x, -1, m)) % m


def main():
    assert all(p % d for d in range(2, isqrt(p) + 1))
    assert (1 + i * i) == p and (p - 1) == 4 * 2187**2
    P3, Q3 = (mul(4 * 729, X) for X in (p0, q0))
    assert P3[0] != Q3[0] and all(mul(3, X) is None for X in (P3, Q3))
    print("order three", P3, Q3)
    poly = orbit(data(sys.argv[1])[0])
    seed = Path(__file__).with_name("seed.gp")
    X, Y = json.loads(subprocess.check_output([sys.argv[1], "-fq", str(seed)]))
    u, v = (int(f(X)) % 17233921 for f in poly)
    sign = 1 if (u - Y * v) % 17233921 == 0 else -1
    assert (u - sign * Y * v) % 17233921 == 0 and u != 0
    print("pole seed", X, Y, "sign", sign)
    h = [nmod_poly([int(c) % p for c in f.coeffs()], p) for f in poly]
    for r in range(1, 7):
        m = 3**r
        T = mul(4 * 3 ** (6 - r), p0)
        symbols = unit(T, m, h)
        B = mul(3, T)
        rows = [(miller(V, p0, m), miller(V, q0, m)) for V in (B, cm(B))]
        print("m", m, "unit", symbols, "Miller", rows, flush=True)
        A, C, k = predict(r)

        def test(a, b):
            return tuple(
                s * pow(x, a, p) * pow(y, b, p) % p for s, (x, y) in zip(symbols, rows)
            )

        print("A", A, "C", C, "k", k, "checks", test(A, C), flush=True)
        assert test(A, C) == (1, 1)
        assert all(
            test(A + u * (m // 3), C + v * (m // 3)) != (1, 1)
            for u in range(3)
            for v in range(3)
            if u or v
        )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    main()
