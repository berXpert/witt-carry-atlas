"""Finite coefficient guards accompanying deeper.md. No graph is an input."""

from collections import Counter
from itertools import product

import pair_jets as p
import transverse as tv

BUDGET = 249  # thirds of a z-unit
SQUARE = tuple("1" + a + v for a, v in product("12", ("12112212", "21221121")))
DEEP = tuple("1" + a + v for a, v in product("12", ("1211221121", "2122112212")))
FIRST = tuple(
    "1" + a + v
    for a, v in product(
        "12",
        (
            "1111",
            "111122",
            "112111",
            "112211",
            "221111",
            "221211",
            "222211",
            "11211212",
            "11221212",
            "22111212",
            "22121212",
            "22222111",
            "22222211",
        ),
    )
)
SECOND = tuple(
    "222" + a + v
    for a, v in product(
        "12",
        (
            "121121",
            "121211",
            "121222",
            "212111",
            "212121",
            "212122",
            "212212",
        ),
    )
)
FRESH = tuple(
    "1" + a + v for a, v in product("12", ("1111", "221111", "221211", "112111"))
)
TWOLONG = ("2221121121", "2222121121")
TWO = tuple("222" + a + v for a, v in product("12", ("221111", "221211", "222211")))
# When there is no short interval for the last correction these are still valid.
LEFT = tuple(w for w in FIRST if "2211" not in w[2:6] and "2212" not in w[2:6])
RIGHT = tuple(w for w in FIRST if w[2:6] not in ("1121", "1122"))


def run(w, kind):
    budget = 489 if w in DEEP else BUDGET
    n = len(w) // 2
    if kind == "fresh":
        r = p.inputs(n, "weak")
        v = p.z(12) + p.marker(15)
        r = [(r[0][0], v)] + [(u, v + p.error(18)) for u, _ in r[1:]]
    elif isinstance(kind, int):
        assert n == 5
        r = tv.prepared(n, "two")
        v = p.z(12) + p.z(15) + kind * p.z(24) + p.marker(25)
        r = [(r[0][0], v)] + [
            (u, v + p.error(19 if i <= 4 else 18)) for i, (u, _) in enumerate(r[1:], 1)
        ]
        r[5] = r[0][0] + p.z(9) + p.z(10) + p.error(11), r[5][1]
    else:
        r = p.inputs(min(n, 4), "R" if kind == "small" else kind)
        for _ in range(4, n):
            r.append((r[0][0] + p.z(9) + p.error(10), r[0][1] + p.error(18)))
    b = 1
    for i, (a, c) in enumerate(zip(w[::2], w[1::2])):
        late = not i and kind in ("late", "left", "right")
        exact = not i and isinstance(kind, int) and a == c == "2"
        r, b = p.step(
            r,
            b,
            int(a),
            int(c),
            kind if late else False,
            budget=budget,
            exact_first=exact,
        )
        if not i and kind == "small":
            assert a == "1" and p.limit == 60
            r[0] = r[0][0], p.marker(18) ** 3 + p.error(63)
    ((x, y),) = r
    d = x.v
    assert d == 6 * 3**n
    p.limit = 5 * d // 2 + budget
    E = (y - b * x**2).seal()
    if w in SQUARE + DEEP:
        assert E.v >= 5 * d // 2
        p.limit = 5 * d + budget
        return (E**2 + x**5).seal(), 5 * d, d
    return E, 5 * d // 2, d


def direct():
    result = Counter()
    for kind, lo, hi, words in (
        ("positive", 0, None, FIRST + SECOND + SQUARE),
        ("minus", 0, None, FIRST + SQUARE),
        ("minus", 0, 6, SECOND),
        ("R", 0, None, SECOND + SQUARE),
        ("small", 0, 3, FIRST),
        ("late", 0, 9, FIRST),
        ("left", 0, 6, FIRST),
        ("left", 6, 9, FIRST),
        ("left", 0, None, LEFT),
        ("right", 0, 6, FIRST),
        ("right", 0, None, RIGHT),
        ("fresh", 0, 3, FRESH),
    ):
        for w in words:
            poly, bound, d = run(w, kind)
            assert tv.winner(poly, bound, d, lo, hi, False), (kind, w, lo, hi)
            result[kind] += 1
    print("interval comparisons", sum(result.values()), dict(result))


def contact():
    result = Counter()
    for w, k in product(TWO + SQUARE + TWOLONG, (-1, 0, 1)):
        poly, bound, d = run(w, k)
        assert d == 1458
        ((degree, m),) = p.winners(poly, 0, None)
        assert m == 0
        gap = degree - bound
        if w in TWOLONG:
            assert gap == (246 if k == 0 else 243)
            assert 5 * gap < d
        else:
            assert 0 < 6 * gap < d
            if w in SQUARE:
                assert gap == 162
        result[gap] += 1
    print("two-zero comparisons", sum(result.values()), dict(result))


def four():
    # 0, +1, -1 denote g. The marker in R can also encode
    # a general u of order at least 6 in the unrestricted test.
    for w in DEEP:
        m, b, d = run(w, "R")
        assert tv.winner(m, b, d, 0, None, True) == (486, 0)
    for kind, g in (("R", 0), ("positive", 1), ("minus", -1)):
        for w in ("1111", "1211", "1122", "1222", "2211"):
            x, y, b = tv.evaluate(w, kind)
            d = x.v
            p.limit = 16 * d
            E = y - b * x**2
            M = E**2 + x**5
            if w == "2211":
                if g == -1:
                    assert p.winners(M, 0, 6) == [(5 * d + 3, 1)]
                else:
                    assert p.winners(M, 0, None) == [(5 * d + 3, 0)]
                continue
            if g:
                assert p.winners(M, 0, None) == [(5 * d + 9, 0)]
            else:
                assert p.winners(M, 0, 2) == [(5 * d + 9, 3)]
            q = g if w[-1] == "1" else -g
            M = (E**3 - q * x**8) ** 2 + x**15
            assert p.winners(M, 0, 2) == [(15 * d + 27, 9)]
    print("four- and twelve-sign comparisons verified")


def half():
    x, y, b = tv.evaluate("2211", "tall")
    p.limit = 300
    E = y - b * x**2
    assert x.v == 54 and b == 1 and (x + p.z(54)).v >= 72
    assert (E**2 + x**5 + p.z(276)).v >= 279
    r, b = p.step(tv.prepared(1, "tall"), 1, 2, 2, exact_first=True)
    ((x, y),) = r
    p.limit = 110
    E = y - b * x**2
    assert b == 2 and (x + p.z(18)).v >= 27
    assert (E**2 + x**5 - p.z(96)).v >= 99
    print("two half-order identities verified")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    half()
    four()
    contact()
    direct()
