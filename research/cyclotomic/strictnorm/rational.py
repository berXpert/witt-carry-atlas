"""Predict the normalized Artin exponent using modular rational-point recurrences."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from numerators.numerators import A, triple

# s_t=d/a for 2*3^t S. Only the signs for P,Q enter the logarithms.
START = ((145, 12), (353, 60), (939905, -114576))


def ratio(u, v, scale, mod):
    def atanh(x):
        # atanh((x-1)/(x+1)) divided by scale, through the cubic term.
        assert (x - 1) % scale == 0
        y = (x - 1) // scale * pow(x + 1, -1, mod) % mod
        return y * (1 + y * y * (scale**2 // 3)) % mod

    return atanh(u) * pow(2 * atanh(v), -1, mod) % mod


def arithmetic(t):
    """Return the raw approximation, its first correction and its quintic correction."""
    scale = 9 ** (t + 1)
    mod = 3 * scale**3
    work = scale * mod
    v = pow(4, 6 * 9**t, work)
    lam = (pow(4, mod, 3 * mod**2) - 1) // (3 * mod)
    h, p = [], []
    for a, d in START:
        for _ in range(t):
            a, d = triple(a, d, work)
        assert d % 3 ** (t + 1) == 0
        p.append((d // 3 ** (t + 1)) * pow(2 * a, -1, mod) % mod)
        h.append(ratio(pow(a, 6, work), v, scale, mod))
    x, y, z = p
    assert (x % 3, y % 3, z % 3) == (2, 2, 1)
    assert (x + y - z) % scale**2 == 0

    def cofactor(x, y):
        return ((x + y) * (y * pow(x, -1, mod) * h[0] + h[1]) - y * h[2]) % mod

    def shift(x):
        return x - 8 * A * pow(5, -1, mod) * scale**2 * x**5

    def adjusted(x, y):
        return (
            cofactor(x, y)
            - 6 * A * pow(lam, -1, mod) * scale * x * y * y * (x + y) ** 2
        ) % mod

    return cofactor(x, y), adjusted(x, y), adjusted(shift(x), shift(y))


def predict(n):
    """Return b_n as a residue modulo 3^n, with alternating orientation."""
    t = max(0, (n - 2) // 6)
    assert n <= 6 * t + 7
    return (-1) ** n * 1360 * 8 * arithmetic(t)[2] % 3**n


def main():
    from divided.point import P, Q, add, height, residue, log_unit

    precision = 61
    mod = 3**precision
    (x, h), (y, k), (_, l) = [height(U, precision) for U in (P, Q, add(P, Q))]
    lam = residue(log_unit(4, precision + 1) / 3, mod)
    value = ((x + y) * (x * k + y * h) - x * y * l) * pow(x * lam, -1, mod) % mod
    print("t digits prediction q/(lambda e_P)")
    for t in range(10):
        scale = 9 ** (t + 1)
        first, second, third = arithmetic(t)
        assert (value - first) % (9 * scale) == 3 * scale
        assert (value - second) % (3 * scale**2) == scale**2
        assert (value - third) % (3 * scale**3) == 0
        print(t, 6 * t + 7, third)
    print("n b_n carry")
    for n in range(1, 13):
        j = predict(n)
        assert (j - (-1) ** n * 1360 * 8 * value) % 3**n == 0
        print(n, j, (j + predict(n - 1)) // 3 ** (n - 1) % 3 if n > 1 else "-")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
