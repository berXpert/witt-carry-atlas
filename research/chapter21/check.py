"""Small exact examples from Chapter 21. Run with Python 3.10+."""
import csv
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt
from pathlib import Path


def partners():
    data = Path(__file__).resolve().parents[1] / "chapter20/data"
    with (data / "81.csv").open() as src:
        rows = [list(map(int, row)) for row in csv.reader(src)]
    assert all(sum(rows[i]) == 40 for i in (35, 58, 8))
    assert [sum(a*b for a, b in zip(rows[35], rows[i])) for i in (58, 8)] == [20, 24]
    with (data / "7000.csv").open() as src:
        ordinary = [list(map(int, row)) for row in csv.reader(src)]
    assert ordinary[35][17] != ordinary[58][17]
    y, z = (0, 1), (1, 0)
    assert Counter(y) == Counter(z)
    assert Counter(zip(y, y))[0, 0] == 1 and Counter(zip(y, z))[0, 0] == 0
    for depth in range(4):
        words = list(product(range(3), repeat=depth))
        for i, j in product(range(depth + 1), repeat=2):
            for x, y in product(words, repeat=2):
                count = sum(x[:i] == w[:i] and w[:j] == y[:j] for w in words)
                k = min(i, j)
                assert count == 3**(depth - max(i, j)) * (x[:k] == y[:k])


def frames():
    def step(x, g):
        return x - g / (2 * (abs(g) + 1))

    for exponent in range(-6, 7):
        s = F(2)**exponent
        up, down = s, 1/s
        assert up * down == 1
        assert down * s == up / s == 1  # pull both gradients back
    assert min((16 / s**2 + s**2, s) for s in (F(2)**i for i in range(-6, 7))) == (8, 2)
    assert step(F(1), F(1))**2 == F(9, 16)
    assert step(F(2), F(1, 2)) * step(F(1, 2), F(2)) == F(11, 36)


def root(x):
    y = F(isqrt(x.numerator), isqrt(x.denominator))
    assert y*y == x
    return y


def paired():
    half = F(1, 2)
    for t, b1, b2, g, m in product((2, 3, 5), (half, F(9, 10)), (half, F(7, 8)),
                                    (half, F(-3, 4)), (F(-1), F(0), F(1, 4))):
        # Constant gradient magnitude through step t makes the root rational.
        v = (1-b2**(t-1))*g*g
        a, b = 1-b1**t, 1-b2**t
        for x, eta, decay, eps in [(0, 1, 0, half), (F(2), F(1, 8), F(1, 10), F(1, 7))]:
            base = (1-eta*decay)*x

            def update(h):
                return base - eta*(b1*m+(1-b1)*h)/a/(root((b2*v+(1-b2)*h*h)/b)+eps)

            plus, minus = update(g), update(-g)
            u, w = (a*(base-y)/eta for y in (plus, minus))
            d = 2*(1-b1)*g/(u-w)
            assert d*(u+w)/(2*b1) == m
            assert (b*(d-eps)**2-(1-b2)*g*g)/b2 == v
            if (t, b1, b2, g, m, x) == (2, half, half, half, F(1, 4), 0):
                assert (v, plus, minus) == (F(1, 8), -half, F(1, 6))


def positive():
    # e = 1, q = 144, w = 0. The roots on the q side are 13, 15, 20.
    def f(p, q, g):
        return (p+g)/(root(F(q+g*g))+1)

    assert [f(F(29, 11), 144, g) == f(F(-19, 11), 0, g)
            for g in (5, 9, 16)] == [True, True, False]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    partners()
    frames()
    paired()
    positive()
    print("Chapter 21 examples passed, including 144 paired inversions and a positive-probe collision.")
