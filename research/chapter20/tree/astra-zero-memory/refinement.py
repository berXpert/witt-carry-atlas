"""Refined graph for 35. See refinement.md and transverse.md.

Choices of blocks are alternatives. Count each address once in the digit
subset automaton. The graph can be generated without running the jet tests.
"""

import argparse
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

import certificate as ce
import continuation as base
from returns import A, T, edges, group_E, interior, short, signs, unpack
from transverse import A3, fourteen, from_short, mmedium, mplus, mR


def checked(s, w):
    """Verify the previous block rules cover every stop of this sign string."""
    if s[0] == "Z":
        s = dict(edges(s))[w[0]]
        w = w[1:]
    assert s[0] == "T" and not len(w) % 2
    for i in range(0, len(w), 2):
        s = dict(edges(s))[w[i : i + 2]]
    return s[1]


def extra(s):
    """Two successive I exits and the reading at e=7/2."""
    yield from base.newedges(s)
    if s[0] == "G" and s[1] in ("earlier", "later", "high2", "high", "hi"):
        e = s[1]
        for c, a, d, k in product(signs, repeat=4):
            w = str(c) + "0" + str(a) + str(d) + "0" + str(k)
            if e in ("earlier", "later", "high2"):
                yield w, ("T", k, "residue", 0)
            elif e == "high":
                if a == d and s[2][1]:
                    yield w, ("T", k, "residue", a * k % 3)
                else:
                    yield w, ("T", k, "seven", a * k % 3)
            elif e == "hi":
                yield w, ("T", k, "inter", 0)
    if (
        s[0] == "T"
        and s[2] == "C"
        and s[5]
        and s[5][0] != -1
        and s[5][1] in ("raised", "fast", "high", "high2", "earlier", "later")
    ):
        t = str(s[1])
        for c, a, d, k in product(signs, repeat=4):
            if a == d:
                continue
            w = "0" + t + t + "0" + str(c) + "0" + str(a) + str(d) + "0" + str(k)
            yield w, ("T", k, "residue", a * k % 3)


def reflect(w, a):
    return w if a == 1 else w.translate(base.FLIP)


def og(x, b):
    return ("OG", x, b)


def orbit(s):
    """Track e=27/10, 81/28 and the two intervening open ranges."""
    if s[0] == "OG":
        _, x, b = s
        for c in signs:
            yield str(c), ("OI", x, b, c, 0)
        yield "0", ("Z", 0, "below")
        return
    _, x, b, c, j = s
    for a in signs:
        yield str(a), ("OI", x, b, c, 1 - j)
        w = "0" + str(a)
        if not j:
            if x == "27":
                yield w, dict(interior(-1, "half", (b * c % 3, False)))[w]
            elif x == "81":
                yield w, ("T", a, "seven", a * b % 3)
            elif x == "pi":
                yield w, ("T", a, "inter", 0)
            elif x == "pm":
                yield w, T(a, "mid")
        else:
            yield w, T(a, "fit" if x == "27" else "fresh")
            yield w + str(a) + "0", og(x, a)
            if x == "81":
                yield w + "0" + str(a) * 2 + "0", ("Mild",)
    yield "00", ("Z", 0, "contact" if j or x != "27" else "base")


def informative(s, w, t):
    """Transport precise orders and residues beyond the base block."""
    if s[0] == "I" and t[0] == "T" and s[1] == 1:
        a = t[1]
        w1 = w + str(a) + "0"
        if s[2] == "half":
            yield w1, og("27", a)
        if s[2] == "seven":
            yield w1, og("81", a)
            yield w + "0" + str(a) * 2 + "0", ("Mild",)
        if s[2] == "mid":
            yield w1, og("pm", a)
        if s[2] == "inter":
            yield w1, og("pi", a)
    if s[0] == "I" and s[2] == "early" and t[0] == "T":
        yield w + str(t[1]) + "0", ("G", "early", 0)
    if s[0] == "G" and s[1] == "3" and t[0] == "T" and w[0] == "0":
        a = t[1]
        w1 = w + str(a) + "0"
        if s[2] in short + ("fast",):
            yield w1, ("G", "early", 0)
        if s[2] in ("high", "high2", "later", "earlier", "hi", "edge"):
            yield w1, og("pi", a)
    if s[0] == "T" and s[1] and t[0] == "T" and w == "0" + str(s[1]):
        y, _, r = unpack(s)
        if y in ("L", "far", "mid", "seven") and r:
            a = s[1]
            key = str(3 - a) * 2
            z = dict(edges(t))[key]
            assert z[2] == "X"
            yield w + key, (*z[:2], "Xi", *z[3:])


def mild():
    """After e=81/28 and one return, the delayed order is 193/56."""
    yield "00", ("Z", 0, "outer")
    for a in signs:
        yield "0" + str(a), T(a, "mid")
        yield str(a) + "00", ("Z", 0, "finite")
        for c in signs:
            yield str(a) + str(c), T(0, "mid")
            yield str(a) + "0" + str(c), ("I", 1, "n", 0)


def longedges(s):
    """Union of the arithmetic proofs, including tests across several returns."""
    if s[0] in ("OG", "OI"):
        yield from orbit(s)
        return
    if s[0] == "Mild":
        yield from mild()
        return
    if s[0] == "ZTEC":
        for a, u in product(signs, group_E):
            w = str(a) + reflect(u, a)
            b = (a * (1 - sum(map(int, u[::2])))) % 3
            assert checked(("Z", 0, "contact"), w) == b
            yield w, T(b, "early")
        return
    if s[0] == "T" and s[2] == "C" and s[5] and s[5][1]:
        h, _ = s[5]
        a = s[1]
        for g, c in ((0, 3 - a), (-1, a)):
            if h == g:
                continue
            w = "0" + str(c) + "0" + str(a) * 2 + "0"
            for d, j in product(signs, repeat=2):
                if g == 0:
                    yield w + str(d) + str(j), ("T", 3 - d, "L", 3 - a, "direct")
                else:
                    yield w + str(d) + str(j), base.D(0, 2)

    if s[0] == "ZDeep":
        yield "0", A3
        for w, t in extra(A):
            if w != "0":
                yield w, t
        for a, u in product(signs, mmedium + from_short("strict")):
            b = (1 - sum(map(int, u[::2]))) % 3
            w = str(a) + reflect(u, a)
            assert checked(A, w) == a * b % 3
            if (
                u in mmedium
                and u not in fourteen
                and u.startswith(("222112", "222212", "222121", "222221"))
            ):
                yield w, T(a * b % 3, "early")
                yield from base.after_pair(w, a * b % 3, 2)
            else:
                yield w, base.D(a * b % 3, 2)
        return
    if s[0] == "Z":
        for a, u in product(signs, from_short(s[2])):
            if len(s) > 3 and a != s[3] and s[2] != "plus":
                continue
            b = (1 - sum(map(int, u[::2]))) % 3
            w = str(a) + reflect(u, a)
            assert checked(s, w) == a * b % 3
            yield w, base.D(a * b % 3, 2)
    for w, t in extra(s):
        yield w, t
        yield from informative(s, w, t)
        if s[0] == "Z" and w == "0" and s[1] == 0 and s[2] in ("strict", "high"):
            yield w, A3
        if s[0] in ("T", "D") and w == "00":
            yield "000", A3
            if t[2] == "contact":
                yield "00", ("ZTEC",)
        if (
            s[0] == "G"
            and s[1]
            in ("half", "seven", "inter", "early", "fit", "mid", "n", "Pi", "Pm", "P")
            and w == "0"
        ):
            yield "00", ("ZDeep", "shallow")
        if s[0] == "GD" and w == "0":
            yield "00", ("ZDeep", "shallow")
    if s[0] == "ZL":
        yield "00", A3
    if s[0] == "T" and s[2] == "C" and len(s) == 7 and s[6][1] == "":
        uses = mplus if s[6][2] == "plus" else mR if s[5] else []
        if s[5] and s[5][0] != -1:
            uses = uses + from_short("positive")
        if s[5] and s[5][0] == -1 and s[5][1]:
            uses = uses + from_short("minus")
        for u in uses:
            b = (1 - sum(map(int, u[::2]))) % 3
            t = s
            for i in range(0, len(u), 2):
                key = reflect(u[i : i + 2], s[1])
                t = dict(edges(t)).get(key)
                if t is None:
                    break
            if t is not None:
                assert t[1] == s[1] * b % 3
                yield reflect(u, s[1]), base.D(t[1], 2)


def blocks():
    states = [A3]
    ix = {A3: 0}
    rows = []
    for s in states:
        r = {}
        for w, t in longedges(s):
            assert w and set(w) <= set("012")
            if t not in ix:
                ix[t] = len(states)
                states.append(t)
            r.setdefault(w, set()).add(ix[t])
        assert r
        rows.append(r)
    return states, rows


def families(m):
    # Every sign from any point in these tails, followed by five zeros.
    for prefix in ("110110", "101011010110", "10110"):
        q = ce.walk(m, prefix)
        seen = set()
        while q not in seen:
            assert q >= 0 and ce.walk(m, "00000", q) == 0
            seen.add(q)
            q = m[q][1]
    assert ce.walk(m, "11011") == ce.walk(m, "1101111")
    for gap, limit in enumerate((1, 11, 15, 15, 15), 1):
        assert ce.run_closure(m, gap, limit)
        assert not ce.run_closure(m, gap, limit + 1)
    print("unbounded final runs and spacing limits verified")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--export",
        type=Path,
        help="save all block proof options and both minimized tables",
    )
    args = parser.parse_args()
    states, rows = blocks()
    tries, raw = base.digit_graph(rows)
    d = ce.minimize(raw)
    sub, gap = ce.universal(d)
    m = ce.minimize(sub)
    sizes = (len(rows), tries, len(raw), len(d), len(sub), len(m))
    print("blocks, tries, digit subsets, digits, mask subsets, masks", sizes)

    assert sizes == (11771, 82883, 256313, 4450, 10193, 1697)
    assert gap == "s0s0s0ssssssss"
    assert sum(r.count(-1) for r in d) == 14
    families(m)
    ce.growth(d, (1, 1, 1), "0.99991642417")
    ce.growth(m, (1, 2), "0.99259362543")
    ce.growth(m, (1, 1), "0.99888889734")
    assert ce.partial(d, 15) == (32753, 14254699, 14348475, F(127, 128))
    if args.export:
        args.export.write_text(
            json.dumps(
                {
                    "entry": 0,
                    "forbidden": -1,
                    "labels": states,
                    "blocks": [{w: sorted(t) for w, t in row.items()} for row in rows],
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
