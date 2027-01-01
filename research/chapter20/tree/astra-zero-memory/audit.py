"""Cross-check all order triples and the observed graph predictions.

Run with a formal order table, optionally followed by the two-place
order table for 35. Both use the format and BFS order of long.cpp.
"""

import argparse
from array import array
from itertools import product
from pathlib import Path

from returns import graph, unpack


def read(path, formal=None):
    orders = array("I")
    with path.open() as f:
        for size in range(16):
            for letters in product("012", repeat=size):
                line = f.readline()
                if (
                    not line
                    and not letters.count("1")
                    and not letters.count("2")
                    and size >= 2
                ):
                    return orders
                word = "".join(letters) or "-"
                label, d, *more = line.split()
                assert label == word
                d = int(d)
                assert d > 0
                if formal is not None:
                    m = formal[len(orders)]
                    assert d == 10 * m and more == [str(8 * m)], (word, d, more, m)
                else:
                    assert not more
                orders.append(d)
        assert f.read() == ""
    return orders


def within(k, y, x):

    if k == "near":
        return 2 * x < y and 9 * y < 20 * x
    if k == "far":
        return 9 * y > 20 * x and 4 * y < 9 * x
    if k == "early":
        return 5 * x < 2 * y and 10 * y < 27 * x
    if k == "fit":
        return 5 * x < 2 * y and 10 * y <= 27 * x
    if k == "fast":
        return 13 * x < 4 * y and 20 * y <= 67 * x
    if k == "Pi":
        return 27 * x < 10 * y and 28 * y < 81 * x
    if k == "Pm":
        return 28 * y > 81 * x and y < 3 * x
    if k == "P":
        return 5 * x < 2 * y < 6 * x
    if k is None:
        return True
    if k == "seven":
        return 3 * y == 7 * x
    if k == "half":
        return 2 * y == 5 * x
    if k == "inter":
        return 7 * x < 3 * y and 2 * y < 5 * x
    if k == "s":
        return 2 * x < y and 4 * y < 9 * x
    if k == "L":
        return 4 * y == 9 * x
    if k == "n":
        return 4 * y > 9 * x and y < 3 * x
    if k == "f":
        return 2 * x < y and 2 * y < 5 * x
    if k == "mid":
        return 4 * y > 9 * x and 3 * y < 7 * x
    if k == "wideN":
        return 2 * x < y and 3 * y < 7 * x
    if k == "3":
        return y == 3 * x
    if k == "short":
        return 3 * x < y and 3 * y < 10 * x
    if k == "low":
        return 3 * x < y and 5 * y < 16 * x
    if k == "raised":
        return 5 * y > 16 * x and 3 * y < 10 * x
    if k == "wide":
        return 3 * x < y and 2 * y < 7 * x
    if k == "high":
        return 2 * y == 7 * x
    if k == "hi":
        return 2 * y > 7 * x and 4 * y < 15 * x
    if k == "high2":
        return 2 * y > 7 * x and 3 * y < 11 * x
    if k == "later":
        return 5 * y > 18 * x and 3 * y < 11 * x
    if k == "earlier":
        return 2 * y > 7 * x and 5 * y < 18 * x
    if k == "edge":
        return 4 * y == 15 * x
    if k == "top":
        return 4 * y > 15 * x and y < 4 * x
    raise ValueError(k)


def run(D, extended=False, refined=False, deeper=False, bands=False):
    deeper = deeper or bands
    if deeper:
        from fractions import Fraction as F

        from deeper import exceptional

        if bands:
            from bands import blocks
        else:
            from deeper import blocks

        S, R = blocks()
        avoid = set(exceptional())
    elif refined:
        from refinement import blocks

        S, R = blocks()
    elif extended:
        from continuation import blocks

        S, R = blocks()
    else:
        S, R, _ = graph()
    n = len(D)
    seen = set()
    tests = 0
    # A block v sends BFS index i to 3**len(v) * i + offset(v).
    # Process lengths in increasing order to skip all invisible blocks.
    jumps = []
    for row in R:
        dest = []
        for v, k in sorted(row.items(), key=lambda item: len(item[0])):
            offset = 0
            for c in v:
                offset = 3 * offset + 1 + int(c)
            dest.append(
                (3 ** len(v), offset, v, k if extended or refined or deeper else [k])
            )
        jumps.append(dest)

    def go(i, j, w):
        nonlocal tests
        if 3 * i + 3 >= n:
            return
        tests += 1
        seen.add(j)
        s = S[j]
        x = D[i]
        u, p, q = D[3 * i + 1 : 3 * i + 4]
        try:
            assert u == x
            if s[0] == "T":
                b = s[1]
                t, e, _ = unpack(s)
                for a, y in enumerate([p, q], 1):
                    if a == b:
                        assert within(t, y, x), (t, y, x)
                        if s[2] in ("X", "Xfast", "Xi", "Xm", "fresh"):
                            assert 5 * x < 2 * y < 6 * x
                        if s[2] == "residue" and not s[3]:
                            assert 9 * y < 22 * x
                    else:
                        assert y == 2 * x
                    ii = (3 * i + a + 1) * 3 + 1
                    if ii + 2 < n:
                        assert D[ii + 1] == D[ii + 2] == 3 * x
                        if a == b:
                            assert within(e, D[ii], x), (e, D[ii], x)
                        else:
                            assert D[ii] == 2 * x
            elif s[0] == "D":
                for a, y in enumerate([p, q], 1):
                    if a == s[1]:
                        assert 7 * x <= 3 * y and 3 * y < 8 * x
                        if 2 * y < 5 * x:
                            # Test y/x = 2 + (1 - 3**(-i))/2 exactly.
                            m = 5 * x - 2 * y
                            assert x % m == 0
                            power = x // m
                            while power % 3 == 0:
                                power //= 3
                            assert power == 1
                        if s[2] == 0:
                            assert 2 * y == 5 * x
                        elif not (refined or deeper):
                            assert 27 * y < 70 * x
                    else:
                        assert y == 2 * x
                    ii = (3 * i + a + 1) * 3 + 1
                    if ii + 2 < n:
                        assert D[ii] == y and D[ii + 1] == D[ii + 2] == 3 * x
            elif s[0] == "Band":
                for a, y in enumerate([p, q], 1):
                    if a != s[1]:
                        assert y == 2 * x
                    elif s[2]:
                        assert 3 * y == 7 * x
                    else:
                        assert 9 * y == 22 * x or (
                            27 * x <= 11 * y and 98 * y <= 243 * x
                        )
            elif s[0] == "BandI":
                assert p == q
                if s[1]:
                    assert 27 * p >= 49 * x and 6 * p <= 11 * x
                else:
                    assert 11 * p >= 18 * x and 49 * p <= 81 * x
            elif s[0] in ("ST", "DirectNear", "DY"):
                for a, y in enumerate([p, q], 1):
                    if a != s[1]:
                        assert y == 2 * x
                    elif s[0] == "DY":
                        assert 15 * x <= 4 * y < 16 * x
                        m = F(x, 4 * x - y)
                        assert m.denominator == 1 and not (
                            m.numerator & (m.numerator - 1)
                        )
                    elif s[0] == "ST":
                        assert within("s", y, x) and F(y, x) not in avoid
                    else:
                        assert within("near", y, x)
            elif s[0] in ("IX", "Ialt"):
                assert p == q and 3 * x < 2 * p < 4 * x
                if s[0] == "Ialt":
                    assert 5 * x == 3 * p if not s[1] else 9 * x == 5 * p
                else:
                    if s[1] in ("sharp", "high"):
                        assert 14 * p == 27 * x if not s[3] else 9 * p == 14 * x
                    if not s[3]:
                        assert 3 * p > 5 * x
            elif s[0] in ("I", "OI"):
                assert 2 * p > 3 * x and p == q < 2 * x
                if s[1] == 1 or (s[0] == "OI" and s[4]):
                    assert 3 * p > 5 * x
                if s[0] == "OI" and not s[4]:
                    assert 3 * p <= 5 * x
            else:
                assert p == q == 2 * x, (p, q, x)
                if s[0] == "OG":
                    prior = (i - 4) // 9
                    assert {
                        "27": 10 * x == 27 * D[prior],
                        "81": 28 * x == 81 * D[prior],
                        "pi": 27 * D[prior] < 10 * x and 28 * x < 81 * D[prior],
                        "pm": 81 * D[prior] < 28 * x and x < 3 * D[prior],
                    }[s[1]]
                if s[0] == "Mild":
                    prior = D[(i - 4) // 9]
                    if deeper:
                        assert 27 * prior < 8 * x and 2 * x < 7 * prior
                    else:
                        assert 56 * x == 193 * prior
                if s[0] == "BandG":
                    prior = D[(i - 4) // 9]
                    assert 18 * x >= 49 * prior and 4 * x <= 11 * prior
                if s[0] == "SpecialG":
                    prior = D[(i - 4) // 9]
                    assert 8 * x > 29 * prior and 40 * x <= 147 * prior
                if s[0] in ("GD", "OG", "Mild", "SpecialG", "BandG") or (
                    s[0] == "G" and s[1] not in ("s", "L", "near", "far", "f", "wideN")
                ):
                    for a in (1, 2):
                        ii = (3 * i + a + 1) * 3 + 1
                        if ii + 2 < n:
                            # The two-sign exit always reads 9 in the preceding T units.
                            prior = (i - 1) // 3
                            prior = (prior - 1) // 3
                            assert D[ii + 1] == D[ii + 2] == 9 * D[prior]
        except AssertionError:
            print(w, s, x, (u, p, q))
            raise
        for mul, offset, v, targets in jumps[j]:
            h = mul * i + offset
            if 3 * h + 3 >= n:
                # All words on this level have the same remaining depth.
                break
            for target in targets:
                go(h, target, w + v)

    go(0, 0, "")
    print(
        len(D),
        "orders,",
        tests,
        "tested block boundaries,",
        len(seen),
        "distinct states with children",
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions to run this audit")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("formal", type=Path)
    parser.add_argument("actual", type=Path, nargs="?")
    parser.add_argument(
        "--depth",
        type=int,
        choices=range(1, 16),
        help="require a complete census through exactly this many digits",
    )
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--bands", action="store_true", help="audit bands.py")
    choice.add_argument("--deeper", action="store_true", help="audit deeper.py")
    choice.add_argument("--refined", action="store_true", help="audit refinement.py")
    choice.add_argument(
        "--extended",
        action="store_true",
        help="audit the union of proof rules in continuation.py",
    )
    args = parser.parse_args()
    formal = read(args.formal)
    if args.depth is not None:
        expected = (3 ** (args.depth + 1) - 1) // 2
        assert len(formal) == expected, ("wrong census depth", len(formal), expected)
    run(formal, args.extended, args.refined, args.deeper, args.bands)
    if args.actual:
        actual = read(args.actual, formal)
        assert len(actual) == len(formal)
        print("all", len(actual), "raw pairs agree with (10f, 8f)")
        run(actual, args.extended, args.refined, args.deeper, args.bands)
