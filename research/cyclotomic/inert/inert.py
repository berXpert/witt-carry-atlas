"""Inert auxiliary places for the one-sided comparison on E34."""

import subprocess
import sys
from pathlib import Path

from flint import fmpz

base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base))
from triplication.strict import log_coordinate, strict_pair
from robertnorm.orbit import data, orbit

P, Q = (-2, 48), (-16, 120)


def add(U, V, p):
    if U is None:
        return V
    if V is None:
        return U
    x, y = U
    u, v = V
    if (x - u) % p:
        s = (v - y) * pow(u - x, -1, p) % p
    elif (y + v) % p == 0:
        return None
    else:
        s = (3 * x * x - 1156) * pow(2 * y, -1, p) % p
    w = (s * s - x - u) % p
    return w, (s * (x - w) - y) % p


def mul(U, n, p):
    V = None
    for bit in bin(n)[2:]:
        V = add(V, V, p)
        if bit == "1":
            V = add(V, U, p)
    return V


def choose(m, a):
    for p in range(12 * m - 1, 2**31, 12 * m):
        if not fmpz(p).is_prime():
            continue
        d = (p + 1) // m
        V = mul(P, d, p)
        if mul(V, m // 3, p) is None:
            continue
        if mul(Q, d, p) == mul(V, a, p):
            T = mul(P, d // 3, p)
            assert mul(T, 3 * m, p) is None and mul(T, m, p) is not None
            return p, T
    raise ValueError("no prime in range")


def strict(r):
    m = 3**r
    x = log_coordinate(145, 12, r)
    y = log_coordinate(353, 60, r)
    return x, y * pow(x, -1, m) % m


def times(u, v, p):
    a, b = u
    c, d = v
    return (a * c - b * d) % p, (a * d + b * c) % p


def power(u, n, p):
    v = (1, 0)
    for bit in bin(n)[2:]:
        v = times(v, v, p)
        if bit == "1":
            v = times(v, u, p)
    return v


def miller(T, m, p):
    # Compute the Miller quotient of i[3]T at (P+R)-(R), R=(0,0).
    # The line through iU, iV has slope -i times the real slope.
    # Its vertical denominator is real and dies in the final exponent.
    def line(U, V):
        x, y = U
        u, v = V
        if x == u and (y + v) % p == 0:
            return (1, 0)
        s = (
            (3 * x * x - 1156) * pow(2 * y, -1, p)
            if x == u
            else (v - y) * pow(u - x, -1, p)
        ) % p
        top = (13872 % p, (s * (578 + x) - y) % p)
        botbar = (0, (y - s * x) % p)
        return times(top, botbar, p)

    B = mul(T, 3, p)
    U = B
    z = (1, 0)
    for bit in bin(m)[3:]:
        z = times(times(z, z, p), line(U, U), p)
        U = add(U, U, p)
        if bit == "1":
            z = times(z, line(U, B), p)
            U = add(U, B, p)
    assert U is None
    return power(z, (p * p - 1) // m, p)


def product(program, f, g, T, m, p):
    points = []
    V = None
    for _ in range(3 * m // 2):
        V = add(V, T, p)
        points.extend(V)
    args = [p, m] + [int(c) % p for c in f.coeffs() + g.coeffs()] + points
    out = subprocess.check_output([program], input=" ".join(map(str, args)).encode())
    u, v, n = map(int, out.split())
    return (u, v), n


def naive(T, m, p, f, g):
    # At the first two levels check every scalar without grouping signs
    # or conjugates. Work in F_p[i], evaluating both polynomials directly.
    n = 3 * m
    units = {s * pow(4, j, n) % n: j for j in range(m) for s in (-1, 1)}
    A = [mul(T, j, p) for j in range(n)]

    def evaluate(poly, x):
        z = (0, 0)
        for c in reversed(poly.coeffs()):
            a, b = times(z, x, p)
            z = ((a + int(c)) % p, b)
        return z

    z = (1, 0)
    for a in range(1, n):
        for b in range(n):
            t = (a * a + b * b) % n
            if not t % 3:
                continue
            u, v = A[a]
            if not b:
                x, y = (-u, 0), (0, v)
            else:
                h, k = A[b]
                inv = pow(-u - h, -1, p)
                s = (k * inv % p, v * inv % p)
                x0, x1 = times(s, s, p)
                x = ((x0 + u - h) % p, x1)
                y0, y1 = times(s, (h - x[0], -x[1]), p)
                y = ((y0 + k) % p, y1)
            c, d = evaluate(f, x), times(y, evaluate(g, x), p)
            top = ((c[0] + d[0]) % p, (c[1] + d[1]) % p)
            bot = ((c[0] - d[0]) % p, (c[1] - d[1]) % p)
            h = times(top, power(bot, p * p - 2, p), p)
            w = -units[t] * a * pow(t, -1, m) % m
            z = times(z, power(h, w, p), p)
    return power(z, (p * p - 1) // m, p)


def witness(r, f, g, program):
    m = 3**r
    x, a = strict(r)
    p, T = choose(m, a)
    M = miller(T, m, p)
    U, count = product(program, f, g, T, m, p)
    if r <= 2:
        assert naive(T, m, p, f, g) == U
    one = (1, 0)
    assert power(M, m, p) == one and power(M, m // 3, p) != one
    assert power(U, m, p) == one
    # The exponent below comes entirely from the rational pole action.
    num, z = strict_pair(a, 3 * m)
    assert z == 0
    d = pow(num, 256, 3 * m)
    c = 4 * (((-1) ** r * 17 * x * pow(256, -1, m)) % m)
    v = pow(d, c, 3 * m)
    k = 0
    for j in range(r):
        lifts = [k + t * 3**j for t in range(3)]
        (k,) = [h for h in lifts if pow(-2, h, 3 ** (j + 2)) == v % 3 ** (j + 2)]
    assert pow(-2, k, 3 * m) == v
    valid = [t for t in range(3) if times(U, power(M, k + t * (m // 3), p), p) == one]
    print("r", r, "p", p, "a", a, "T", T, "terms", count, flush=True)
    print(
        "U",
        U,
        "M",
        M,
        "action",
        v,
        "k",
        k,
        "j",
        20 * k % m,
        "offsets",
        valid,
        flush=True,
    )
    assert valid == [0]


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 4 or sys.argv[3] not in ("6", "7"):
        raise SystemExit("usage: python3 -B inert.py /path/to/gp /path/to/product 6|7")
    f, g = orbit(data(sys.argv[1])[0])
    for r in range(1, int(sys.argv[3]) + 1):
        witness(r, f, g, sys.argv[2])
