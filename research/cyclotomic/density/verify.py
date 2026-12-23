"""Check the raw paired unit symbols and the two predicted Miller columns."""

from pathlib import Path
import sys
import subprocess
from math import isqrt

base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base))
import onesided.split as s
from triplication.strict import log_coordinate, strict_pair


def specialize(r, f, g, *, level, cofactor, witnesses):
    p, P, Q = s.p, s.p0, s.q0
    m = 3**r
    n = 3 * m
    T = s.mul(cofactor * 3 ** (level - r), P)
    data = [m] + [int(poly[j]) % p for poly in (f, g) for j in range(257)]
    V = None
    for _ in range(n // 2):
        V = s.add(V, T)
        data.extend(V)
    w = [0] * n
    c = [0] * n
    for j in range(m):
        v = pow(4, j, n)
        for t in (v, n - v):
            c[t] = 2 * pow(t, -1, m) % m
            w[t] = -j * c[t] % m
    raw = subprocess.check_output(
        [sys.argv[2]], input=" ".join(map(str, data + w + c)).encode()
    )
    u, v, c, d, count = map(int, raw.split())
    print(r, count, u, v, c, d, flush=True)
    assert (c, d) == (1, 1) and count == 2 * m * m
    B = s.mul(3, T)
    rows = [(s.miller(Z, P, m), s.miller(Z, Q, m)) for Z in (B, s.cm(B))]
    # A pair of integer witnesses. The proof needs no height matrix.
    sign = (-1) ** r
    A = (-1) ** (level - r) * witnesses[0] % m
    C = (-1) ** (level - r) * witnesses[1] % m
    x = log_coordinate(145, 12, r)
    a = log_coordinate(353, 60, r) * pow(x, -1, m) % m
    k = (A + C * a) % m
    num, den = strict_pair(a, n)
    assert den == 0
    pole = pow(num, 256, n)
    exponent = 4 * (sign * 17 * x * pow(256, -1, m) % m)
    assert pow(-2, k, n) == pow(pole, exponent, n)

    def check(a, b):
        return tuple(
            z * pow(x, a, p) * pow(y, b, p) % p for z, (x, y) in zip((u, v), rows)
        )

    print(rows, A, C, k, 20 * k % m, check(A, C), flush=True)
    assert check(A, C) == (1, 1)
    assert all(
        check(A + t * m // 3, C + l * m // 3) != (1, 1)
        for t in range(3)
        for l in range(3)
        if t or l
    )


def run(p, i, level, cofactor, witnesses):
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit(
            "usage: python3 -B " + sys.argv[0] + " /path/to/gp /path/to/paired"
        )
    assert all(p % d for d in range(2, isqrt(p) + 1))
    assert (i * i + 1) % p == 0
    s.p, s.i = p, i
    s.p0 = P = (p - 2, 48)
    s.q0 = Q = (p - 16, 120)
    m = 3**level
    a, b = [s.mul(cofactor * m, X) for X in (P, Q)]
    assert a[0] != b[0] and all(s.mul(3, U) is None for U in (a, b))
    assert all(s.mul(m, s.add(X, s.R)) is not None for X in (P, Q))
    f, g = s.orbit(s.data(sys.argv[1])[0])
    for r in range(1, level + 1):
        specialize(r, f, g, level=level, cofactor=cofactor, witnesses=witnesses)


if __name__ == "__main__":
    run(26344908181, 26344238955, 8, 68, (2460, 1717))
