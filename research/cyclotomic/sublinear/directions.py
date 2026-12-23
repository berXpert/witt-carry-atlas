"""Direction polynomials on E34 and finite checks of the three image formulas."""

import sys
from collections import Counter
from pathlib import Path

base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base))
from inert.inert import choose, miller, mul, power, strict, strict_pair, times
from robertnorm.orbit import data, orbit


def cardinal(d, b):
    # A has been scaled to 1. Only the image size is needed.
    if b % 3:
        return d
    if b % 9 != 3:
        return 2 * d // 3
    return 2 if d == 9 else 4 * d // 27


def profiles():
    # Exhaust every normalized coefficient pair, including nonzero shifts.
    for j in range(1, 8):
        d = 3**j
        q = [pow(-2, k, d) for k in range(d)]
        counts = Counter()
        for b in range(d):
            f = [(v * (1 + b * k)) % d for k, v in enumerate(q)]
            size = len(set(f) | {-u % d for u in f})
            assert size == cardinal(d, b)
            counts[size] += 1
            if d >= 81:
                # Trace over each of the three branches. Vanishing as a
                # cyclotomic sum follows from equal counts on cubic fibers.
                def zero(sample):
                    c = Counter(sample)
                    return all(c[t] == c[(t + d // 3) % d] for t in c)

                assert sum(zero(f[s::3]) for s in range(3)) >= 2
        print("d", d, "degree:count", sorted(counts.items()))


def unit_table(p, m, T, coeff):
    # All Gaussian units, with no signature or conjugation shortcut.
    n = 3 * m
    c = [[int(t) % p for t in reversed(poly.coeffs())] for poly in coeff]

    def evaluate(h, x):
        z = (0, 0)
        for v in h:
            a, b = times(z, x, p)
            z = ((a + v) % p, b)
        return z

    points = [mul(T, j, p) for j in range(n)]
    table = {}
    for a in range(n):
        for b in range(n):
            if not (a * a + b * b) % 3:
                continue
            if not a:
                u, v = points[b]
                x, y = (u, 0), (-v, 0)
            elif not b:
                u, v = points[a]
                x, y = (-u, 0), (0, v)
            else:
                # [a+ib](iT) = i[a]T - [b]T
                u, v = points[a]
                h, k = points[b]
                inv = pow(-u - h, -1, p)
                slope = k * inv % p, v * inv % p
                x0, x1 = times(slope, slope, p)
                x = (x0 + u - h) % p, x1
                y0, y1 = times(slope, (h - x[0], -x[1]), p)
                y = (y0 + k) % p, y1
            A, B = evaluate(c[0], x), times(y, evaluate(c[1], x), p)
            top = ((A[0] + B[0]) % p, (A[1] + B[1]) % p)
            bot = ((A[0] - B[0]) % p, (A[1] - B[1]) % p)
            assert top != (0, 0) and bot != (0, 0)
            value = times(top, power(bot, p * p - 2, p), p)
            table[a, b] = power(value, (p * p - 1) // m, p)
    assert len(table) == 8 * m**2
    return table


def actual(r, coeff):
    m = 3**r
    n = 3 * m
    x, a = strict(r)
    p, T = choose(m, a)
    numerator, z = strict_pair(a, n)
    assert z == 0
    c = 4 * ((-1) ** r * 17 * x * pow(256, -1, m) % m)
    action = pow(numerator, 256 * c, n)
    (b,) = [t for t in range(m) if pow(-2, t, n) == action]
    table = unit_table(p, m, T, coeff)
    ell = {s * pow(4, j, n) % n: j for j in range(m) for s in (1, -1)}
    one = (1, 0)

    def project(w):
        C = U = one
        for u, v in table:
            t = (u * u + v * v) % n
            R = u * pow(t, -1, m) % m
            Y = table[w * u % n, w * v % n]
            U = times(U, power(Y, -ell[t] * R % m, p), p)
            C = times(C, power(Y, R, p), p)
        M = miller(mul(T, w, p), m, p)
        return C, U, M

    C, U, M = project(1)
    seen = {h: set() for h in (0, 1, 3)}
    traces = [(0, 0)] * 3
    for w in range(1, n):
        if w % 3 == 0:
            continue
        cw, uw, mw = project(w)
        assert cw == power(C, w, p)
        shift = power(C, w * ell[w * w % n], p)
        assert uw == times(power(U, w, p), shift, p)
        assert mw == power(M, w, p)
        for h in seen:
            value = times(uw, power(mw, b + h, p), p)
            seen[h].add(value)
        if w % 3 == 1:
            s = ell[w * w % n] % 3
            value = times(uw, power(mw, b, p), p)
            traces[s] = tuple((t + v) % p for t, v in zip(traces[s], value))
    sizes = [len(s) for s in seen.values()]
    assert C == one and seen[0] == {one}
    assert sizes == [1, 2 * m // 3, 1 if m == 3 else 2 * m // 9]
    assert traces == [(m // 3, 0)] * 3
    print("m", m, "p", p, "directions", 2 * m, "degrees", sizes, "traces", traces)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("usage: python3 -B directions.py /path/to/gp")
    profiles()
    coeff = orbit(data(sys.argv[1])[0])
    for r in range(1, 4):
        actual(r, coeff)
