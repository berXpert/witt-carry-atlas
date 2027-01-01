"""Union with the sign-continuation proofs. Read continuation.md for the guards.

These are sufficient proof choices, not disjoint alternatives. Determinize on
digits before counting, or before requiring all sign choices on a mask.
"""

import argparse
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

import certificate as ce
from returns import (
    A,
    T,
    X_flags,
    col,
    edges,
    group_C,
    interior,
    remember,
    short,
    signs,
    unpack,
)

FLIP = str.maketrans("12", "21")
FIVE = ("1111", "1122", "1211", "1222")


def D(b, h):
    return ("D", b, h)


def after_pair(w, b, h):
    for a, c in product(signs, repeat=2):
        yield w + str(a) + str(c), D((b - a) % 3, min(2, h + 1))


def continued(s):
    """Only the conclusions valid along the entire ongoing sign stream."""
    if s[0] == "GD":
        yield "0", ("Z", 0, "finite")
        for a in signs:
            yield str(a), ("I", 1, "n", 0)
        return
    _, b, h = s
    yield "00", ("Z", 0, "contact") if not b else ("Z", 0, "plus", 3 - b)
    for a in signs:
        g = (1 + a * b) % 3
        if g == 2:
            g = -1
        size = None if h == 1 else ("short" if b else "regular")
        yield "0" + str(a), remember(col(a, 1, (g, size)), "return")
        yield str(a) + "0", ("GD",) if a == b else ("ZL", "direct")
    yield from after_pair("", b, h)


def phase(s, w, t):
    """Starting phase for (1) followed by at least one further pair."""
    if t[2] == "early" and (s[0] != "T" or t[1]):
        if s[0] == "T" and len(s) == 7 and s[-1][2] == "plus":
            # The contact formula can give 144/54 = 8/3.
            suffix = s[-1][1] + w
            if suffix in group_C or suffix.translate(FLIP) in group_C:
                return None
        return 2
    if t[2] in X_flags and (s[2] in ("fresh", "fit") or (s[5] and s[5][1] in short)):
        return 1
    if s[0] == "I" and s[1:3] == (1, "half"):
        assert t[2] == "fit"
        return 0
    if s[0] == "G" and s[1] == "3" and s[2] in short + ("high",) and w[0] == "0":
        assert t[2] in ("fresh", "fit")
        return 0
    return None


def slow(k):
    """Initialize the special half column with its opposite-pair test."""
    return dict(interior(-1, "half", (2, True)))["0" + str(k)]


def from_z(mode):
    if mode in ("strict", "high", "outer", "base"):
        for a, u in product(signs, group_C):
            w = str(a) + (u if a == 1 else u.translate(FLIP))
            yield from after_pair(w, -a, 2)
    if mode in ("strict", "high", "outer"):
        for a, k in product(signs, repeat=2):
            c = 3 - a
            yield str(a) + str(c) * 3 + "0" + str(c) * 2 + "0" + str(k), slow(k)
    if mode == "finite":
        for a, c, d, k in product(signs, repeat=4):
            w = str(a) * 2 + "0" + str(c) + str(d) + "0" + str(k)
            if c == 3 - a:
                yield w, slow(k)
            if c != d:
                yield w, D(k, 0)
    if mode in ("finite", "below"):
        for a, c, k in product(signs, repeat=3):
            w = str(a) * 2 + str(c) + "0" + str(k)
            yield w, remember(col(k, 1, (1, "regular")), "return")


def from_column(s, w, t):
    _, prefix, origin = s[-1]
    if len(prefix) != 2 or origin not in ("plus", "close"):
        return
    z = s[4][0]
    if t[0] == "T" and "0" not in w:
        u = prefix + w
        if z == 1:
            u = u.translate(FLIP)
        if origin == "plus" and u in FIVE:
            assert t[1] in signs
            yield w, D(t[1], 2)
            for c, d, k in product(signs, repeat=3):
                q = w + str(t[1]) + "0" + str(c) + str(d) + "0" + str(k)
                yield q, D(k, 0)
                if c == z:
                    yield q, slow(k)
        if origin == "close" and u in ("1122", "1222"):
            assert t[1] in signs
            yield w, T(t[1], "early")
            yield from after_pair(w, t[1], 2)
    if origin == "plus" and t[:2] == ("G", "half") and prefix in ("11", "22"):
        assert prefix == str(z) * 2 and w[0] == str(z)
        for c, a in product(signs, repeat=2):
            word = w + str(c) + str(3 - c) + "0" + str(a)
            yield word, D(a, 0)
            if c == z:
                yield word, slow(a)


def newedges(s):
    if s[0] in ("D", "GD"):
        yield from continued(s)
        return
    for w, t in edges(s):
        yield w, t
        if s[0] == "T" and len(s) == 7:
            yield from from_column(s, w, t)
        if t[0] != "T":
            continue
        h = phase(s, w, t)
        if h is not None:
            yield from after_pair(w, t[1], h)
        if s[0] == "I" and s[1:3] == (-1, "half") and s[3][1]:
            yield w, D(t[1], 0)
        if (
            s[0] == "G"
            and t[2] == "inter"
            and (
                (w[0] == "0" and s[1] in ("raised", "fast"))
                or (w[0] != "0" and s[1] in ("earlier", "later", "high2"))
            )
        ):
            yield w, ("T", t[1], "residue", 0)
    if s[0] == "G" and s[1] == "half" and s[2][1]:
        for c, a, d, k in product("12", repeat=4):
            yield c + "0" + a + a + "0" + d + "0" + k, D(int(k), 0)
    if s[0] == "Z":
        yield from from_z(s[2])
    if s[0] == "T" and s[1] and s[2] != "L":
        t, _, r = unpack(s)
        if (t == "half" and r == "h") or s[2] in X_flags:
            a = str(3 - s[1])
            for c in signs:
                yield "0" + a + a + "0" + str(c) + "0", ("ZL", "direct")


def blocks():
    states = [A]
    ix = {A: 0}
    rows = []
    for s in states:
        r = {}
        for w, t in newedges(s):
            assert w and set(w) <= set("012")
            if t not in ix:
                ix[t] = len(states)
                states.append(t)
            r.setdefault(w, set()).add(ix[t])
        assert r
        rows.append(r)
    return states, rows


def digit_graph(rows):
    trie = [[set() for _ in range(3)] for _ in rows]
    for i, r in enumerate(rows):
        seen = {"": i}
        for w, d in r.items():
            for j in range(1, len(w)):
                if w[:j] not in seen:
                    seen[w[:j]] = len(trie)
                    trie.append([set() for _ in range(3)])
                    trie[seen[w[: j - 1]]][int(w[j - 1])].add(seen[w[:j]])
            trie[seen[w[:-1]]][int(w[-1])].update(d)
    assert all(any(row) for row in trie)
    ix = {(): -1, (0,): 0}
    subsets = [(0,)]
    result = []
    for q in subsets:
        row = []
        for d in range(3):
            nxt = tuple(sorted({y for j in q for y in trie[j][d]}))
            if nxt not in ix:
                ix[nxt] = len(subsets)
                subsets.append(nxt)
            row.append(ix[nxt])
        assert max(row) >= 0
        result.append(tuple(row))
    return len(trie), result


def families(d, m):
    for suffix in FIVE + group_C:
        for w in ("1" + suffix, ("1" + suffix).translate(FLIP)):
            todo = {ce.walk(d, w)}
            seen = set()
            while todo:
                i = todo.pop()
                assert i >= 0
                seen.add(i)
                todo.update(set(d[i][1:]) - seen)
    q = ce.walk(m, "11011")
    assert q >= 0 and ce.walk(m, "11", q) == q
    seen = set()
    q = ce.walk(m, "01", q)
    while q not in seen:
        assert q >= 0 and ce.walk(m, "000", q) == 0
        seen.add(q)
        q = ce.walk(m, "1", q)
    for i in range(1, 12):
        assert ce.walk(m, "1101011010" + "1" * i + "0000") == 0
    assert ce.walk(m, "1101011010" + "1" * 12) == -1
    assert ce.walk(m, "1101011010" + "1" * 8 + "000") == 0
    for spacing, limit in enumerate([1, 9, 11, 11], 1):
        assert ce.run_closure(m, spacing, limit)
        assert not ce.run_closure(m, spacing, limit + 1)
    print("free sign cylinders, two repeatable families and spacing limits verified")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--export",
        type=Path,
        help="save all block proof options and both minimized tables",
    )
    args = parser.parse_args()
    states, rows = blocks()
    tries, raw = digit_graph(rows)
    d = ce.minimize(raw)
    sub, gap = ce.universal(d)
    m = ce.minimize(sub)
    sizes = (len(rows), tries, len(raw), len(d), len(sub), len(m))
    print("blocks, tries, digit subsets, digits, mask subsets, masks", sizes)
    assert sizes == (11727, 51982, 155149, 4090, 4349, 842)
    assert gap == "s" * 12
    families(d, m)
    ce.growth(d, (1, 1, 1), "0.99983787532")
    ce.growth(m, (1, 2), "0.99115486316")
    ce.growth(m, (1, 1), "0.99844266199")
    assert ce.partial(d, 15) == (32717, 14010987, 14344207, F(31, 32))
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
