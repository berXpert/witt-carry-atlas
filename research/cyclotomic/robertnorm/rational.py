"""Read the strict cofactor from three reduced rational values of the odd quotient."""

import sys
from math import gcd, isqrt

from orbit import A, base, orbit, data

sys.path.insert(0, str(base))
from numerators.numerators import triple
from strictnorm.rational import START, arithmetic


def homogeneous(coef, x, z):
    u = coef[-1]
    k = 1
    for c in reversed(coef[:-1]):
        k *= z
        u = u * x + c * k
    return u


def rational_value(p, q, t, point):
    a, d = point
    for _ in range(t):
        # Integer recurrence with a modulus strictly above both magnitudes.
        limit = 1 << (9 * max(abs(a).bit_length(), abs(d).bit_length()) + 32)
        a, d = triple(a, d, limit)
        if d > limit // 2:
            d -= limit
    y2 = a * a * (a**4 + A * d**4)
    y = isqrt(y2)
    assert y * y == y2
    if (y + a**3) % 3:
        y = -y
    assert (y + a**3) % 3 == 0
    u = homogeneous(p, a * a, d * d)
    v = y * d**3 * homogeneous(q, a * a, d * d)
    assert gcd(u + v, u - v) == 1
    return u + v, u - v


def formal_parameter(p, q, t, numer, denom):
    """Recover w=s/(2*3^(t+1)) from H to precision 4t+5."""
    step = 2 * 3 ** (t + 1)
    scale = step**3 * q[-1]
    assert (denom - numer) % 3 ** (3 * t + 5) == 0
    mod = 3 ** (4 * t + 6)
    val = (
        (denom - numer)
        // 3 ** (3 * t + 5)
        * pow((denom + numer) * (scale // 3 ** (3 * t + 5)), -1, mod)
        % mod
    )

    def image(w):
        s = step * w
        z = s * s

        def rev(row, precision=mod):
            out = 0
            for a in row:
                out = (out * z + a) % precision
            return out

        root = 1
        for _ in range((4 * t + 6).bit_length()):
            root = (root + (1 + A * z * z) * pow(root, -1, mod)) * pow(2, -1, mod) % mod
        assert (root**2 - 1 - A * z * z) % mod == 0
        return (
            w**3
            * root
            * (rev(q, 9 * mod) // 9)
            * pow((q[-1] // 9) * rev(p), -1, mod)
            % mod
        )

    w = val % 3
    assert w in (1, 2)
    for j in range(1, 4 * t + 5):
        (w,) = [
            b
            for b in (w, w + 3**j, w + 2 * 3**j)
            if (image(b) - val) % 3 ** (j + 2) == 0
        ]
    return w


def cofactor(p, q, t, values):
    D = 9 ** (t + 1)
    m = 3 * D * D

    def log_quotient(value, scale):
        z = pow(value, m, scale * m * m) - 1
        assert z % (scale * m) == 0
        return z // (scale * m)

    lam = log_quotient(4, 3)

    def corrected(w):
        return (w - 8 * A * D * D * w**5 * pow(5, -1, m)) % m

    x, y, z = [corrected(formal_parameter(p, q, t, u, v)) for u, v in values]
    assert (x + y - z) % m == 0
    h, k, l = [
        log_quotient(u * v, D // 3) * pow(2048 * lam, -1, m) % m for u, v in values
    ]
    raw = ((x + y) * (y * pow(x, -1, m) * h + k) - y * l) % m
    beta = (
        (24 * (2 * p[254] - p[255] ** 2) * pow(1024, -1, m) - 2 * A)
        * pow(lam, -1, m)
        % m
    )
    corrected = (raw + 3 * D * beta * x * y * y * (x + y) ** 2) % m
    return raw, corrected


def main():
    p, q = [list(map(int, P.coeffs())) for P in orbit(data(sys.argv[1])[0])]
    print("degrees", len(p) - 1, len(q) - 1, "top", p[-3:], q[-3:])
    for t in range(3):
        values = [rational_value(p, q, t, point) for point in START]
        raw, result = cofactor(p, q, t, values)
        D = 9 ** (t + 1)
        assert result == arithmetic(t)[2] % (3 * D * D)
        assert (result - raw) % (9 * D) == 3 * D
        print("t", t, "trits", 4 * t + 5, "raw", raw, "corrected", result)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("usage: python3 rational.py /path/to/gp")
    main()
