"""Additional carry information and restricted sign tests. See deeper.md.

As in refinement.py, a state's outgoing blocks are proof choices. The
digit graph is the subset construction on all prefixes of those blocks.
"""

import argparse
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

import certificate as ce
import continuation as base
import deeper_jets as jets
import refinement as rf
from returns import T, X_flags, col, edges, long, remember, short, signs, unpack

A = rf.A3
DD = ("ZL", "direct")
MILD = ("Mild",)
letters = "12"


def exceptional():
    """Remove precisely the exceptional orders needed for this invariant."""
    pending = [F(20, 9)]
    for t in pending:
        inv = [F(9, 2) / t]
        if t < F(19, 9):
            inv.append(2 * t - 2)
        for x in inv:
            if 2 < x < F(9, 4) and x not in pending:
                pending.append(x)
    return sorted(pending)


def small(s):
    """Stable subfamily of 2<t<9/4, and sharper direct tests."""
    tag = s[0]
    if tag in ("ST", "DirectNear"):
        b = s[1]
        for w, t in edges(T(b, "s" if tag == "ST" else "near")):
            if t[0] == "T" and "0" not in w:
                t = (tag, t[1])
            if t[0] == "ZL":
                t = ("SZ",) if tag == "ST" else DD
            if tag == "ST" and t[0] == "G":
                t = ("SG",)
            yield w, t
    if tag == "SG":
        yield "0", ("Z", 0, "outer")
        for a in signs:
            yield str(a), ("ST", a)
    if tag == "SZ":
        yield "0", ("Z", 0, "outer")
        for a in signs:
            yield str(a), ("T", a, "L", 3 - a, "bridge")
    if tag in ("SZ", "ZLU"):
        for a, c in product(signs, repeat=2):
            w = str(a) * 2 + "0" + str(c)
            yield w, ("ST", (c - a) % 3)
            if tag == "ZLU":
                yield w, ("DirectNear", (c - a) % 3)
    if tag == "SpecialG":
        for w, t in edges(("G", "later", 0)):
            if w[0] == "0" and w != "00":
                yield w, ("ST", t[1])
            elif "0" not in w:
                yield w, T(0, "inter")
            else:
                yield w, t


def tail(s, words, src=""):
    """A direct or square test, only after checking earlier stops."""
    for u in words:
        w = rf.reflect(u, s[1])
        try:
            b = rf.checked(s, w)
        except KeyError:
            continue
        assert b == (1 - sum(map(int, u[::2]))) * s[1] % 3
        if u not in jets.SQUARE + jets.DEEP:
            yield src + w, T(b, "early")
        yield src + w, base.D(b, 2)


def double_zero():
    for a, u in product(signs, jets.TWO + jets.SQUARE + jets.TWOLONG):
        w = str(a) + rf.reflect(u, a)
        b = rf.checked(("Z", 0, "contact"), w)
        if u not in jets.SQUARE:
            yield w, T(b, "early")
        if u not in jets.TWOLONG:
            yield w, base.D(b, 2)


def half(w, b):
    """Tie, zero, two signs, zero, sign after a half-order reading."""
    for c, d, k in product(letters, repeat=3):
        yield w + str(b) + "0" + c + d + "0" + k, base.D(int(k), 0)


def four_tests(s, h, z):
    for u in base.FIVE + ("2211",):
        w = rf.reflect(u, s[1])
        try:
            b = rf.checked(s, w)
        except KeyError:
            continue
        assert b
        if u in base.FIVE:
            if z in short:
                yield w, base.D(b, 2)
            if h or z in short:
                yield from half(w, b)
        elif h != -1 or z in short:
            yield from half(w, b)


def dyadic(a):
    b = str(a)
    yield "0" + str(3 - a), ("DY", 3 - a)
    for d, j in product(letters, repeat=2):
        yield "0" + b + b + "0" + d + j, base.D(0, 2)


def repeated(s):
    """R with tag (h,z). A jump or repeat uses the exact old tag."""
    h, z = s[5]
    a = s[1]
    b, c = str(a), str(3 - a)
    yield from four_tests(s, h, z)
    yield from tail(s, jets.DEEP)
    yield from tail(s, jets.SQUARE)
    if h != -1 or z:
        yield from tail(s, jets.SECOND)
    if h or z in short + ("wide", "fast", "earlier", "later", "high2", "hi", "edge"):
        yield from tail(s, jets.FIRST)
    elif z == "top":
        yield from tail(s, jets.LEFT)

    change = "0" + c
    t = dict(edges(s))[change]
    if h == 0:
        if z == "edge":
            yield from dyadic(a)
        if z == "high":
            yield change, ("DY", 3 - a)
        if z in ("earlier", "later", "hi", "high2"):
            for d, j in product(letters, repeat=2):
                yield change + "0" + c + c + "0" + d + j, base.D(0, 2)
        if z in ("high2", "earlier", "later", "edge", "top"):
            yield from tail(t, jets.FIRST, change)
    else:
        if h == -1 and z:
            yield from tail(t, jets.FIRST, change)
        if h == 1:
            assert z in (None, "regular")
            yield from tail(t, jets.FIRST if z else jets.RIGHT, change)
        if z in short + long:
            for v, d, u in product(letters, repeat=3):
                w = change + c + "00" + v + "0" + v + v + "0" + d + "0" + u
                yield w, T((int(u) - int(v)) % 3, "near")
        if h == -1 and z == "fast":
            yield "0" + b + b + "0", ("SpecialG",)


def from_G(s):
    _, e, q = s
    if e in ("raised", "fast"):
        for a, c in product(letters, repeat=2):
            yield a + c, ("DirectNear", 0) if e == "raised" else T(0, "s")
    if e in ("top", "edge"):
        for a in signs:
            yield "0" + str(a), ("DirectNear", a)
        for c, a, t in product(letters, repeat=3):
            yield c + "0" + a + "0" + t, T(int(t), "fit")
    if e == "far":
        for a in signs:
            yield str(a), ("ST", a)
    if e == "3":
        if q in ("earlier", "later", "high2", "hi", "edge", "top"):
            for a in signs:
                yield "0" + str(a) + "0" + str(a) * 2 + "0", MILD
        if q in ("earlier", "later", "high2", "high"):
            for a, c in product(letters, repeat=2):
                yield a + c, ("DirectNear", 3 - int(a))
                if q == "high":
                    yield a + c, ("ST", 3 - int(a))
        if q in ("high", "edge", "top"):
            for a in letters:
                yield a + "0", ("ZLU",)
        if q in ("high", "earlier", "later", "hi", "top", "high2", "edge"):
            yield from repeat_mild()
        if q == "raised":
            yield from fast_bridge(False)
    if e in ("later", "earlier", "high", "high2"):
        for c, a, k in product(letters, repeat=3):
            yield c + "0" + a + "0" + k + "0" + k + k + "0", MILD
    if e == "half":
        for a in signs:
            yield from half("0" + str(a), a)
    if e == "seven" and q:
        for c, a, d, k in product(letters, repeat=4):
            yield (
                c + "0" + a + a + "0" + d + "0" + k,
                ("T", int(k), "residue", int(a) * int(k) % 3),
            )


def repeat_mild():
    for a, b in product(letters, repeat=2):
        yield "0" + a + "0" + a + "0" + a + a + "00" + b, ("DirectNear", int(b))


def fast_bridge(exact):
    for a, c in product(letters, repeat=2):
        b = str(3 - int(a))
        w = "0" + a + "0" + b + "0" + a + a + "0" + c
        yield w + "0", DD
        if exact:
            yield w + "0", ("ZLU",)
        for j in letters:
            yield w + j, ("ST" if exact else "DirectNear", 3 - int(c))


def from_T(s):
    b, k = s[1:3]
    t, _, r = unpack(s)
    if (
        t in ("half", "inter", "P", "early", "fit", "3", "fast") + short + long
        or k == "fresh"
    ):
        yield "00", ("Ztwo",)
    if k in ("fit", "fresh"):
        yield from tail(s, jets.FRESH)
    if k == "C" and s[5]:
        yield from repeated(s)
    if k in X_flags or (
        k == "C" and b and not s[5] and (t == "inter" or (not t and r == "h"))
    ):
        for a in signs:
            flag = (-1 if a == b else 0, "raised") if b else (1, "regular")
            yield "0" + str(a), remember(col(a, 1, flag), "return")
    if not b:
        if r == "fixed":
            for a, c in product(letters, repeat=2):
                yield "0" + a + a + "0" + c + "0", DD
        return

    same, opp = str(b), str(3 - b)
    if k in X_flags or (k == "C" and t == "half" and r == "h"):
        for d in signs:
            w = "0" + opp + opp + "0" + str(d)
            yield w + "0", ("ZLU",)
            for j in letters:
                yield w + j, ("DirectNear", 3 - d)
        for c, j in product(letters, repeat=2):
            w = "0" + same + same + "0" + c
            yield w + j, ("ST", 0)
            yield w + "0" + j, ("ST", int(j))
            yield w + "0" + j, ("DirectNear", int(j))
        for a, d in product(signs, repeat=2):
            w = "0" + same + same + "00" + str(a) + "0" + str(d)
            yield w, remember(col(d, 1, (-1 if a == d else 0, "low")), "return")
    if k == "L":
        for c, d in product(letters, repeat=2):
            w = "0" + same + same + "0" + c
            yield w + d, ("ST", 0)
            yield w + "0" + d, ("ST", int(d))
    if k == "residue":
        for c, a in product(letters, repeat=2):
            yield same + "0" + c + "0" + a + "0" + a + a + "0", MILD
    if t == "seven":
        for c in letters:
            yield "0" + opp + opp + "0" + c + "0", DD
    if t in ("L", "mid", "seven"):
        for a in signs:
            yield "0" + same + same + "00" + str(a), ("T", a, "residue", 0)
    if k in ("L", "far", "mid", "seven"):
        for a in signs:
            yield "0" + same + "0" + same + same + "00" + str(a), T(a, "mid")


def inside(e, a, par):
    for c in signs:
        yield str(c), ("IX", e, a, 1 - par)
        w = "0" + str(c)
        if not par:
            # q=27/4e; t=81/8e
            if e in ("top", "edge"):
                yield w, T(c, "fit")
            elif e in ("high", "sharp", "later", "earlier", "high2", "mild"):
                yield w + "0" + str(c) * 2 + "0", ("Mild",)
        else:
            if e in ("high", "sharp"):
                yield w, ("T", c, "residue" if e == "sharp" else "seven", c * a % 3)
            if e in ("earlier", "later", "high2"):
                yield w, ("T", c, "residue", 0)
            if e == "hi":
                yield w, T(c, "inter")
            if e == "mild":
                yield w, T(c, "mid")


def more(s):
    if s[0] == "IX":
        yield from inside(*s[1:])
        return
    if s[0] == "G" and s[1] == "half":
        for a, c, d in product("12", repeat=3):
            yield "0" + a * 2 + "0" + c + d, ("Ialt", 0)
    if (
        s[0] == "G"
        and s[1] in ("high", "earlier", "later", "high2", "hi", "edge", "top")
        or s[0] == "Mild"
    ):
        e = "mild" if s[0] == "Mild" else s[1]
        for c, a in product(signs, repeat=2):
            yield str(c) + "0" + str(a), ("IX", e, a if e == "high" else 0, 0)
    if (
        s[0] == "T"
        and s[1]
        and (s[2] in X_flags or s[2] == "C" and unpack(s) == ("half", "half", "h"))
    ):
        b = str(3 - s[1])
        for c, a in product("12", repeat=2):
            yield "0" + b + "0" + b + b + "0" + c + "0" + a, ("IX", "sharp", int(a), 0)

    tag = s[0]
    if tag in ("ST", "SG", "SZ", "ZLU", "DirectNear", "SpecialG"):
        yield from small(s)
        return
    if tag == "Ztwo":
        yield from double_zero()
        return
    if tag == "DY":
        yield from dyadic(s[1])
        return
    if tag == "Ialt":
        if not s[1]:
            for a in signs:
                yield "0" + str(a), base.D(a, 0)
        for a in signs:
            yield str(a), ("Ialt", 1 - s[1])
        return
    if tag == "HH":
        for a, c, d in product(letters, repeat=3):
            yield a + str(3 - int(a)) * 3 + "0" + c + d, ("Ialt", 0)
        return
    yield from rf.longedges(s)
    if tag == "G":
        yield from from_G(s)
    if tag == "T":
        yield from from_T(s)
    if tag == "D" and s[2] == 1:
        b = s[1]
        for a in signs:
            g = (1 + a * b) % 3
            yield (
                "0" + str(a),
                remember(
                    col(a, 1, (-1 if g == 2 else g, "short" if b else "regular")),
                    "return",
                ),
            )
    if tag in ("T", "D"):
        yield "00", ("HH",)
        if tag == "D" or s[2] not in ("near", "s", "wide", "?", "f"):
            for a in signs:
                if a != s[1]:
                    yield str(a) + "0", ("ZLU",)
    if tag == "I" and s[1] == 1 and s[2] in ("mid", "seven"):
        for a in letters:
            yield "0" + a + "0" + a + a + "0", MILD
        yield from repeat_mild()
    if tag == "OI" and s[4] and s[1] == "pm":
        for a in letters:
            yield "0" + a + "0" + a + a + "0", MILD
    if tag == "I" and s[1:3] == (1, "half"):
        yield from fast_bridge(True)
    if s == A or tag == "Z" and s[2] == "outer":
        for b, c, a in product(letters, repeat=3):
            yield b + str(3 - int(b)) * 3 + "0" + c + c + "0" + a, base.D(int(a), 0)
    if s == A:
        for a, c, d, k in product(letters, repeat=4):
            w = rf.reflect("1221110" + c + d + "0" + k, int(a))
            yield w, base.D(int(w[-1]), 0)
    if s == A or tag == "Z" and s[2] in ("strict", "high", "plus"):
        for a, c, d, u, v in product(letters, repeat=5):
            w = a + str(3 - int(a)) * 3 + "0" + c + d
            yield w + u + v, ("Ialt", 0)


def blocks():
    states = [A]
    ix = {A: 0}
    rows = []
    for s in states:
        r = {}
        for w, t in more(s):
            assert w and set(w) <= set("012")
            if t not in ix:
                ix[t] = len(states)
                states.append(t)
            r.setdefault(w, set()).add(ix[t])
        assert r
        rows.append(r)
    return states, rows


def families(m):
    for gap, limit in enumerate((1, 11, 15, 15, 15), 1):
        assert ce.run_closure(m, gap, limit) and not ce.run_closure(m, gap, limit + 1)
    for prefix, bound in (("101011010", 7), ("1010", 6)):
        for n in range(1, bound + 1):
            q = ce.walk(m, prefix + "11" * n + "0")
            seen = set()
            while q not in seen:
                assert q >= 0 and ce.walk(m, "0000", q) == 0
                seen.add(q)
                q = m[q][1]
    print("spacing limits and unbounded final runs verified")


def check_orders():
    B = exceptional()
    assert len(B) == 14 and F(19, 9) not in B
    # The order 19/9 is the constant branch of the non-tied exit.
    for v in (
        F(25, 12),
        F(49, 24),
        F(13, 6),
        F(27, 13),
        F(54, 25),
        F(19, 9),
        F(89, 40),
    ):
        assert 2 < v < F(9, 4) and v not in B
    assert B[-1] == F(20, 9)
    print("excluded orders", ", ".join(map(str, B)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--export",
        type=Path,
        help="Write the block alternatives and minimized digit and mask graphs",
    )
    args = parser.parse_args()
    check_orders()
    states, rows = blocks()
    tries, raw = base.digit_graph(rows)
    d = ce.minimize(raw)
    sets, gap = ce.universal(d)
    m = ce.minimize(sets)
    sizes = (len(rows), tries, len(raw), len(d), len(sets), len(m))
    print("blocks, tries, digit subsets, digits, mask subsets, masks", sizes)
    assert sizes == (11809, 150128, 451167, 4981, 30057, 3880)
    assert gap == "ss00" + "s" * 12
    assert sum(r.count(-1) for r in d) == 14
    families(m)
    ce.growth(d, (1, 1, 1), "0.99996266902")
    ce.growth(m, (1, 2), "0.99588932640")
    ce.growth(m, (1, 1), "0.99951445198")
    assert ce.partial(d, 15) == (2**15, 3**15, 3**15, F(1))
    assert ce.partial(d, 16) == (65533, 42956609, 43046481, F(2033, 2048))
    if args.export:
        args.export.write_text(
            json.dumps(
                {
                    "entry": 0,
                    "forbidden": -1,
                    "labels": states,
                    "blocks": [{w: sorted(t) for w, t in r.items()} for r in rows],
                    "digits": d,
                    "masks": m,
                },
                separators=(",", ":"),
            )
            + "\n"
        )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
