"""Verify the additional sign-run tests. See transverse.md for the proof."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product

import pair_jets as p
from returns import group_E

A3 = ("ZDeep", "tall")
mplus = [
    "1111",
    "1122",
    "1211",
    "1222",
    "2112",
    "111212",
    "112121",
    "121212",
    "122121",
    "211121",
    "212111",
    "212122",
    "212211",
    "212222",
    "11121121",
    "11122111",
    "11122122",
    "11122211",
    "11122222",
    "11211111",
    "11211122",
    "11211211",
    "11211222",
    "12121121",
    "12122111",
    "12122122",
    "12122211",
    "12122222",
    "12211111",
    "12211122",
    "12211211",
    "12211222",
    "21111111",
    "21111122",
    "21111211",
    "21111222",
    "21112212",
    "21211212",
    "21212121",
    "21221212",
    "21222121",
]
mR = [
    "2112",
    "111212",
    "112121",
    "121212",
    "122121",
    "211121",
    "212111",
    "212122",
    "212211",
    "212222",
    "11121121",
    "11122111",
    "11122122",
    "11122211",
    "11122222",
    "11211111",
    "11211122",
    "11211211",
    "11211222",
    "11212212",
    "12121121",
    "12122111",
    "12122122",
    "12122211",
    "12122222",
    "12211111",
    "12211122",
    "12211211",
    "12211222",
    "12212212",
    "21111111",
    "21111122",
    "21111211",
    "21111222",
    "21112212",
    "21211212",
    "21212121",
    "21221212",
    "21222121",
]
mmedium = [
    "2211",
    "222122",
    "222222",
    "2221121121",
    "2222121121",
    "2221212111",
    "2222212111",
]
mmedium += ["1" + c + w for c, w in product("12", ["12112212", "21221121"])]
fourteen = [
    "111211221121",
    "112122112212",
    "112122121111",
    "112122121122",
    "112122121211",
    "112122121222",
    "112122122211",
    "121211221121",
    "122122112212",
    "122122121111",
    "122122121122",
    "122122121211",
    "122122121222",
    "122122122211",
    "222112112212",
    "222121212111",
    "222121212211",
    "222121221121",
    "222212112212",
    "222221212111",
    "222221212211",
    "222221221121",
]
mmedium += fourteen

# Budgets in thirds of a z-unit. Cutoffs are exclusive.
budgets = dict(
    zip(
        mmedium,
        [60] * 3
        + [170] * 8
        + [651, 490, 220, 220, 220, 220, 77] * 2
        + [490, 248, 248, 490] * 2,
    )
)


def from_short(mode):
    A = ["2211"]
    B = ["222122", "222222"]
    C = ["22211212", "22221212"]
    F = ["22212121", "22222121"]
    H = ["111212", "121212"]
    J = ["112121", "122121"]
    K = ["11121121", "12121121"]
    M = ["11212212", "12212212"]
    if mode in ("contact", "plus"):
        return A + F + H + J + K
    if mode == "high":
        return B + C + F + H + J + K
    if mode == "outer":
        return A + B + C + F + H + J + K
    if mode in ("below", "finite"):
        return A + B + C + F + J + K
    if mode == "close":
        return A + B + C + F + H + J + K + M
    if mode == "positive":
        return A + B + C + F
    if mode == "minus":
        return A + B
    if mode == "strict":
        return A + B
    return []


def prepared(n, kind):
    """Strong starts after a further zero and the T00 subclass."""
    if kind not in ("tall", "shallow", "two"):
        assert n <= 4
        return p.inputs(n, kind)
    p.limit = 10**6
    x = -p.z(6)
    v = p.z(12) + p.z(15)
    if kind == "two":
        v += p.marker(24)
    else:
        v += -p.z(21)
        v += -p.z(24) + p.error(25) if kind == "tall" else p.marker(21)
    pairs = [(x, v)]
    for i in range(1, n + 1):
        u = x + int(i >= 2) * p.z(9)
        if i == 1:
            u += p.z(10) + p.z(11) + p.z(12) + p.error(13)
        elif i <= 3:
            u += p.z(10) + p.z(11) + p.error(12)
        elif i == 4:
            u += p.z(10) + p.error(11)
        else:
            u += p.error(10)
        pairs.append((u, v + p.error(19 if i <= 3 else 18)))
    return pairs


def evaluate(word, kind, budget=66):
    assert len(word) % 2 == 0 and len(word) >= 4
    r = prepared(len(word) // 2, kind)
    b = 1
    for i, (a, c) in enumerate(zip(word[::2], word[1::2])):
        exact_first = not i and kind in ("shallow", "tall", "two") and a == c == "2"
        r, b = p.step(r, b, int(a), int(c), budget=budget, exact_first=exact_first)
    ((x, y),) = r
    assert x.v == 6 * 3 ** (len(word) // 2)
    return x, y, b


def winner(M, target, d, lo, hi, closed):
    win = p.winners(M, lo, hi)
    if not win or (closed and p.winners(M, lo, lo) != win):
        return None
    ((k, m),) = win
    assert not m or hi is not None
    left = k + m * lo - target
    right = k + m * (hi or 0) - target
    if left < 0 or (left == 0 and (not m or closed or lo == hi)):
        return None
    if 6 * right > d or (6 * right == d and (not m or lo == hi)):
        return None
    return k - target, m


def test(word, kind, lo, hi, closed=False, budget=66):
    x, y, b = evaluate(word, kind, budget)
    d = x.v
    p.limit = 5 * d // 2 + budget
    E = (y - b * x**2).seal()
    u = winner(E, 5 * d // 2, d, lo, hi, closed)
    if u:
        return "E", u
    assert 2 * E.v >= 5 * d
    p.limit = 5 * d + budget
    M = (E**2 + x**5).seal()
    v = winner(M, 5 * d, d, lo, hi, closed)
    assert v, (word, kind, lo, hi, closed, budget, sorted(M.p)[:4])
    return "M", v


def direct():
    results = Counter()
    for mode, kind, lo, hi, closed in (
        ("strict", "strict", 0, None, False),
        ("high", "high", 0, None, False),
        ("contact", "contact", 0, None, False),
        ("plus", "contact", 0, None, False),
        ("contact", "outer", 0, 3, True),
        ("outer", "outer", 0, 3, True),
        ("below", "weak", 0, 2, False),
        ("below", "weak", 2, 5, False),
        ("close", "close", 0, F(3, 2), False),
        ("positive", "R", 0, None, False),
        ("positive", "positive", 0, None, False),
        ("minus", "minus", 0, 6, False),
    ):
        for w in from_short(mode):
            label, _ = test(w, kind, lo, hi, closed)
            results[label] += 1
    assert from_short("finite") == from_short("below")
    print("direct short guards", dict(results))
    results.clear()
    for w, budget in budgets.items():
        for kind, hi in (("tall", 0), ("shallow", 3)):
            label, _ = test(w, kind, 0, hi, budget=budget)
            if len(w) == 10 and w.startswith("22"):
                assert label == "E"
            results[label] += 1
    print("long guards", dict(results))


def two():
    for w in group_E:
        x, y, b = evaluate(w, "two", 140)
        assert x.v == 486 and b
        p.limit = 5 * x.v // 2 + 87
        E = (y - b * x**2).seal()
        out = {(k - 5 * x.v // 2, n): c for (k, n), c in E.p.items() if k < p.limit}
        assert out == {(81, (0,) * 9): 2, (81, (0,) * 3): 2, (84, ()): 1}, out
    print("T00 group E identity")


def interior(jet, d, index, scale):
    # The reference Y is negative. The exponent denominator is odd.
    result = {}
    for (j, n), v in jet.p.items():
        delta = d * (2 * index + 1) - 2 * j
        assert delta > 0 or delta < 0 or not n
        if delta <= 0:
            continue
        assert not n and j >= d * index
        i = 0
        while delta < d:
            delta *= 3
            i += 1
        assert delta == d
        result[i] = v * scale * (-1) ** i % 3
    return result


def projected(x, y, b):
    d = x.v
    P = interior(x, d, 1, -1)
    Q = interior(y, d, 2, 1)
    assert Q.get(0, 0) == b
    Q[0] = -b % 3
    assert P[0] == 1
    k = max(max(P), max((i for i, t in Q.items() if t), default=-1))
    terms = defaultdict(int)
    # -Q * X/Y + P * (J/Y^2+b). Lift to the same Frobenius scale.
    for coeffs, jet, index in ((Q, x, 1), (P, y, 2)):
        for j, h in coeffs.items():
            for (i, n), u in jet.p.items():
                multiplier = 3 ** (k - j)
                gap = (2 * i - d * (2 * index + 1)) * multiplier
                if gap <= 0 or gap * 9 >= 5 * d:
                    continue
                key = gap, tuple(v for v in n for _ in range(multiplier))
                terms[key] += u * h * (-1) ** j
    pure = [g for (g, n), v in terms.items() if v % 3 and not n and 3 * g != d]
    assert pure
    first = min(pure)
    assert all(g > first or not n or not v % 3 for (g, n), v in terms.items())
    return F(first, 2 * d)


def rows():
    for kind, words in (("plus", mplus), ("R", mR)):
        results = Counter()
        for w in words:
            x, y, b = evaluate(w, kind)
            E = (y - b * x**2).seal()
            assert (
                b
                and p.winners(E, 0, 0) == [(E.v, 0)]
                and F(E.v, x.v) in (F(7, 3), F(5, 2))
            )
            results[projected(x, y, b)] += 1
        print("projected", kind, len(words), "guards", len(results), "distinct gaps")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    assert len(budgets) == len(mmedium) == 33
    rows()
    two()
    direct()
