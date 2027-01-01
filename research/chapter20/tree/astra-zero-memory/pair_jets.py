"""Check the guarded sign tests using independent remainder variables.

A monomial (k, names) represents z**((k - sum(weights[n]))/3)
times all named variables. Only the combined weight k is needed. Variable
zero is the distinguished series whose exact order can vary in an interval.
All other names stand for arbitrary series satisfying their lower bounds.
Each precision below is exclusive, in thirds of a z-unit.
"""

from collections import Counter
from contextlib import contextmanager
from itertools import count

from returns import group_A, group_B, group_C, group_D, group_E, group_R, nine

names = count(1)
limit = 10**6


compress = False


@contextmanager
def collect_products():
    """Bound products of two arbitrary remainders by one fresh remainder."""
    global compress
    old = compress
    compress = True
    try:
        yield
    finally:
        compress = old


class Poly:
    def __init__(self, p):
        self.p = {k: v % 3 for k, v in p.items() if v % 3}
        self.v = min((k for k, _ in self.p), default=10**9)

    def __add__(self, other):
        p = Counter(self.p)
        p.update(other.p)
        return Poly(p)

    def __neg__(self):
        return Poly({k: -v for k, v in self.p.items()})

    def __sub__(self, other):
        return self + -other

    def __mul__(self, other):
        if isinstance(other, int):
            return Poly({k: other * v for k, v in self.p.items()})
        if self.v + other.v >= limit:
            return Poly({})
        if compress:

            def split(x):
                a, r = {}, {}
                for key, v in x.p.items():
                    (r if any(key[1]) else a)[key] = v
                return Poly(a), Poly(r)

            u, r = split(self)
            v, t = split(other)
            value = u.product(other) + r.product(v)
            if r.v + t.v < limit:
                value += error(r.v + t.v)
            return value
        return self.product(other)

    def product(self, other):
        p = Counter()
        items = sorted((k, v) for k, v in other.p.items() if k[0] + self.v < limit)
        for (a, x), c in self.p.items():
            if a + other.v >= limit:
                continue
            for (b, y), d in items:
                if a + b >= limit:
                    break
                p[a + b, tuple(sorted(x + y))] += c * d
        return Poly(p)

    __rmul__ = __mul__

    def __pow__(self, n):
        global limit
        assert n > 0
        if n * self.v >= limit:
            return Poly({})
        if n == 1:
            return self
        if n % 3 == 0:
            return Poly(
                {
                    (3 * k, tuple(sorted(x * 3))): c
                    for (k, x), c in self.p.items()
                    if 3 * k < limit
                }
            ) ** (n // 3)
        # Discard only terms already too expensive after the last factor.
        limit -= self.v
        try:
            tail = self ** (n - 1)
        finally:
            limit += self.v
        return self * tail

    def seal(self):
        # Cover all missing summands regardless of their coefficients.
        return Poly({k: v for k, v in self.p.items() if k[0] < limit}) + error(limit)


def error(k):
    return Poly({(k, (next(names),)): 1})


def marker(k):
    return Poly({(k, (0,)): 1})


def z(k):
    return Poly({(k, ()): 1})


def step(r, beta, a, c, late=False, *, budget=66, exact_first=False):
    global limit
    X, J = r[0]
    d = X.v
    # Terms retained below these cutoffs only use H below max(ca-2d,cb-6d).
    # H^2 costs H+2d and H^4 costs H+6d, even before cancellation.
    ca = min(6 * d, 9 * d // 2 + budget)
    cb = min(10 * d, 15 * d // 2 + budget)
    limit = max(ca - 2 * d, cb - 6 * d)
    H = J - a * X**2
    limit = ca
    M = a * X**4 + X**5 - c * H**2
    limit = cb
    L = -a * X**6 + c * H**4
    out = []
    for h, (U, V) in enumerate(r[1:]):
        limit = ca
        X1 = (U**3 + M).seal()
        if exact_first and not h:
            # For the refined Z inputs only. See transverse.md.
            assert d == 6 and a == c == 2 and beta == 1
            limit = 39
            X1 = (U**3 + a * X**4 + X**5 - c * (J - a * X**2) ** 2 + z(36)).seal()
        limit = cb
        J1 = (V**3 + L + int(h > 0) * X**9).seal()
        if late and not h:
            assert d == 6 and a == beta == 1 and cb == 60
            if late == "late":
                J1 = marker(63)
            elif late == "right":
                J1 = -z(63) + marker(63)
            elif late == "left":
                J1 = z(63) + marker(63)
            else:
                raise AssertionError(late)
        out.append((X1, J1))
    return out, (beta - a) % 3


def inputs(n, kind):
    global limit
    limit = 10**6
    X = -z(6)
    if kind == "P":
        X = z(6)
        W = marker(15)
        return [(X, W)] + [(X + error(10), W + error(18)) for _ in range(n)]
    if kind in ("R", "late", "left", "right", "minus", "positive"):
        W = (
            z(12)
            + {
                "R": marker(18),
                "late": error(21),
                "left": error(21),
                "right": error(21),
                "positive": -z(18) + marker(18),
                "minus": z(18) + marker(18),
            }[kind]
        )
        U = [X + z(10) + error(12)]
        U += [
            X + z(9) + z(10) + error(12 if kind in ("late", "left", "right") else 11)
            for _ in range(2)
        ]
        U += [X + z(9) + error(10)]
        return [(X, W)] + [
            (u, W + error(21 if h == 0 else 18)) for h, u in enumerate(U[:n])
        ]
    weak = kind in ("weak", "close")
    if weak:
        W = z(12) + (-1 if kind == "close" else 1) * z(15) + marker(15)
    else:
        W = (
            z(12)
            + z(15)
            + {
                "plus": error(18),
                "outer": marker(18),
                "strict": -z(21) + marker(21),
                "high": z(21) + marker(21),
                "contact": marker(21),
            }[kind]
        )
    U = []
    for i in range(1, n + 1):
        x = X + int(i >= 2) * z(9)
        if i == 4:
            x += error(10)
        else:
            x += z(10) + (error(11) if weak else z(11) + error(12))
        U.append(x)
    return [(X, W)] + [(x, W + error(18)) for x in U]


def signed(word, kind):
    n = len(word) // 2
    r = inputs(n, kind)
    b = int(kind != "P")
    for j, (a, c) in enumerate(zip(word[::2], word[1::2])):
        r, b = step(
            r,
            b,
            int(a),
            int(c),
            kind if not j and kind in ("late", "left", "right") else None,
        )
    ((X, J),) = r
    assert X.v == 6 * 3**n and b
    return (J - b * X**2).seal()


def winners(E, lo, hi):
    """Unique leading monomial on an open interval, including a possible
    infinite right endpoint. Compare the affine valuations at both ends.
    The variable has weight already included in k. Arguments are *extra*
    orders in thirds above that weight.
    """

    def wins(k, n):
        for j, other in E.p:
            if (j, other) == (k, n):
                continue
            slope = other.count(0) - len(n)
            left = j - k + slope * lo
            right = slope if hi is None else j - k + slope * hi
            if left < 0 or right < 0 or (not left and not right):
                return False
        return True

    if not E.p:
        return []
    # Any winner must be minimal immediately to the right of lo.
    # The full comparison still checks ties and both endpoints.
    k, n = min(E.p, key=lambda z: (z[0] + z[1].count(0) * lo, z[1].count(0)))
    return [(k, len(n))] if not any(n) and wins(k, n) else []


def prove(kind, words, lo=0, hi=None, baseline=0):
    for word in words:
        E = signed(word, kind)
        # For a lower endpoint known only weakly, also check that exact point.
        for left, right in [(lo, hi)] + ([(lo, lo)] if baseline else []):
            ks = winners(E, left, right)
            assert len(ks) == 1, (word, kind, left, right, ks, sorted(E.p)[:8])
            k, m = ks[0]
            d = 6 * 3 ** (len(word) // 2)
            assert 2 * (k + m * left) >= 5 * d and (
                2 * (k + m * left) > 5 * d or (m and right != left)
            )
            assert not m or right is not None
            assert 10 * (k + m * (right or 0)) < 27 * d, (word, kind, k, m, d)
            # The transverse coefficient argument needs an order different
            # from 8/3. Equality only at a missing endpoint is harmless.
            L = 3 * (k + m * left) - 8 * d
            U = 3 * (k + m * (right or 0)) - 8 * d
            assert L > 0 or U < 0 or (L * U == 0 and L != U), (kind, word, L, U)
    return len(words)


def ninth():
    """Check the matching contact just above relative order 145.5."""
    global limit
    for word in nine:
        for kind, lo, hi in (
            ("plus", 0, 0),
            ("weak", 1, 5),
            ("R", 0, 0),
            ("R", 0, None),
        ):
            r = inputs(4, kind)
            b = 1
            for a, c in zip(word[::2], word[1::2]):
                r, b = step(r, b, int(a), int(c))
            ((X, J),) = r
            assert b and X.v == 486
            E = (J - b * X**2).seal()
            limit = 3 * X.v * 5 // 2 + 135
            polynomial = (E**3 + X**7).seal()
            assert winners(polynomial, lo, hi) == [(3648, 0)]
    print("matching contact after nine signs verified")


def main():
    ninth()
    AB = group_A + group_B
    CD = group_C + group_D
    tests = 0
    tests += prove("P", ("1212", "2121"), 0, 3)
    tests += prove("plus", AB, baseline=True)
    tests += prove("strict", group_C + group_D + group_E)
    tests += prove("high", group_C + group_E)
    tests += prove("contact", group_D)
    tests += prove("outer", CD + group_E, 0, 3, True)
    tests += prove("weak", CD + group_E, 0, 5)
    tests += prove("weak", AB, 0, 2)
    tests += prove("weak", AB, 2, 5)
    tests += prove("close", AB + CD + group_E, 0, 2)
    tests += prove("R", group_B, baseline=True)
    tests += prove("R", group_A, 0, 2, True)
    basic = tuple(w for w in group_A if len(w) == 6 or w.endswith("222211"))
    left = tuple(w for w in group_A if w.endswith(("112111", "112211")))
    right = tuple(w for w in group_A if w.endswith(("221111", "221211")))
    assert set(group_A) == set(basic + left + right)
    tests += prove("late", basic, 0, 3, True)
    tests += prove("late", left + right)
    tests += prove("left", basic + left)
    tests += prove("right", basic + right)
    assert winners(signed("111111", "late"), 0, 3) == [(423, 1)]
    tests += prove("R", group_C + group_R + group_D + group_E, 0, None)
    tests += prove("positive", group_C + group_R + group_D + group_E)
    tests += prove("minus", group_C + group_R + group_D, 0, 6)
    tests += prove("minus", group_E, 0, 4)
    print(tests, "guarded pair tests verified")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
