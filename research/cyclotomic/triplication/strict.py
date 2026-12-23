"""One strict rational combination and its cyclotomic height residue."""

from pathlib import Path
import sys

base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base))
from numerators.numerators import A, triple

P2 = (21025, 144)
Q2 = (124609, 3600)
DIFF = (11730625, 254016)


def twice(p, m):
    x, z = p
    return (x * x - A * z * z) ** 2 % m, 4 * x * z * (x * x + A * z * z) % m


def plus(p, q, difference, m):
    x, z = p
    y, w = q
    h, k = difference
    inv = pow(h, -1, m)
    u = (x * y - A * z * w) ** 2 * inv % m
    v = (2 * (x * w + y * z) * (x * y + A * z * w) - u * k) * inv % m
    assert (v * k - (x * w - y * z) ** 2) % m == 0
    return u, v


def strict_pair(a, m):
    """Return the canonically scaled x-coordinate of 2(Q-aP) modulo m."""
    p, q, r, t = (1, 0), P2, Q2, DIFF
    for bit in bin(a)[2:]:
        mid = plus(p, q, P2, m)
        off = plus(p, t, DIFF, m)
        if bit == "0":
            p, q, r, t = twice(p, m), mid, plus(p, r, Q2, m), off
        else:
            p, q, r, t = mid, twice(q, m), off, plus(q, t, Q2, m)
    return r


def log_coordinate(a, d, r):
    depth = (r + 3) // 4
    scale = 3**depth
    m = 3**r
    for _ in range(1, depth):
        a, d = triple(a, d, scale * m)
    assert d % scale == 0
    return d // scale * pow(2 * a, -1, m) % m


def exponent(r):
    m = 3**r
    x = log_coordinate(145, 12, r)
    y = log_coordinate(353, 60, r)
    a = y * pow(x, -1, m) % m
    num, den = strict_pair(a, 3 * m)
    assert den == 0 and num % 3 == 1
    rhs = pow(num, 2720 * x, 3 * m)
    b = 0
    # Read the base-4 coordinate one trit at a time.
    for i in range(r):
        delta = rhs * pow(4, -b, 3 * m) % (3 * m)
        assert (delta - 1) % 3 ** (i + 1) == 0
        b += 3**i * (((delta - 1) // 3 ** (i + 1)) % 3)
    assert pow(4, b, 3 * m) == rhs
    return x, y, a, num, rhs, b


def exact_pair(a):
    from fractions import Fraction as F

    def add(p, q):
        x, y = p
        u, v = q
        slope = (3 * x * x + A) / (2 * y) if p == q else (v - y) / (u - x)
        w = slope * slope - x - u
        return w, slope * (x - w) - y

    r = (F(-16), F(120))
    for _ in range(a):
        r = add(r, (F(-2), F(-48)))
    x = add(r, r)[0]
    return x.numerator, x.denominator


def main():
    from strictnorm.rational import predict

    for a in range(19):
        x, d = exact_pair(a)
        assert strict_pair(a, 3**70) == (x % 3**70, d % 3**70)
    print("Exact reduced coordinates checked for a=0..18")
    print("r x y a numerator 4^B B signed")
    last = 0
    for r in range(1, 62):
        x, y, a, num, rhs, b = exponent(r)
        assert (b - last) % 3 ** (r - 1) == 0
        last = b
        signed = (-1) ** r * b % 3**r
        assert signed == predict(r)
        if r <= 7 or r in (12, 27, 54, 61):
            print(r, x, y, a, num, rhs, b, signed)
    print("Signed exponents agree at all 61 levels")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    main()
