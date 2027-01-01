"""Final zero-memory rules at the length-16 checkpoint. See bands.md."""

import argparse
import json
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path

import certificate as ce
import continuation as base
import deeper as dp
import refinement as rf
from bands_jets import TESTS
from returns import T, X_flags, edges, signs, unpack


def enter(state, word, method, prefix=""):
    """Certify intermediate stops before using the test at the last sign."""
    for k in signs:
        w = str(k) + rf.reflect(word, k)
        b = rf.checked(state, w)
        assert b == k * (1 - sum(map(int, word[::2]))) % 3
        yield prefix + w, base.D(b, 2)
        if method == "E":
            yield prefix + w, T(b, "early")


def more(s):
    if s[0] == "Band":
        _, b, v = s
        # Ordinary zero exits. The pair retains the coefficient at 7/3.
        alias = ("T", b, "seven", v) if v else T(b, "inter")
        for w, t in edges(alias):
            if "0" not in w:
                a, c = map(int, w)
                u = (b - a) % 3
                t = ("Band", u, (v + u * (a - c * u * u)) % 3)
            yield w, t
        return
    if s[0] == "BandG":
        yield "0", ("Z", 0, "below")
        for a in signs:
            yield str(a), ("BandI", 0)
        return
    if s[0] == "BandI":
        for a in signs:
            yield str(a), ("BandI", 1 - s[1])
            if s[1]:
                yield "0" + str(a), T(a, "fresh")
                yield "0" + str(a) * 2 + "0", ("BandG",)
            else:
                yield "0" + str(a), ("Band", a, 0)
        yield "00", ("Z", 0, "contact")
        return

    yield from dp.more(s)
    if s == rf.A3:
        for w, (_, method) in TESTS["tall"].items():
            yield from enter(rf.A, w, method)
    if s[0] == "Z" and s[2] in ("outer", "finite", "below"):
        kind = "outer" if s[2] == "outer" else "finite"
        for w, (_, method) in TESTS[kind].items():
            if kind == "outer" or w[2:6] != "1212":
                yield from enter(s, w, method)
    if s[0] == "G" and s[1] == "half":
        for w, (_, method) in TESTS["finite"].items():
            if w[2:6] == "1212":
                yield from enter(("Z", 0, "finite"), w, method, "0")
    if s[0] == "I" and s[1:3] == (1, "half"):
        for w, (_, method) in TESTS["contact"].items():
            yield from enter(("Z", 0, "contact"), w, method, "00")
    if s[0] == "T" and s[1]:
        t, _, test = unpack(s)
        if s[2] in X_flags or (t in ("inter", "seven", "half") and test == "h"):
            a, b = str(s[1]), str(3 - s[1])
            yield "0" + a + b * 3 + "0", ("BandG",)


def blocks():
    states = [rf.A3]
    ix = {rf.A3: 0}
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


def short_runs(d):
    """Shortest omission when no three adjacent positions can be signs."""
    queue = [(0, 0, "")]
    seen = {(0, 0)}
    for i, run, w in queue:
        for a, j in enumerate(d[i]):
            k = run + 1 if a else 0
            if k > 2:
                continue
            v = w + str(a)
            if j < 0:
                return v
            if (j, k) not in seen:
                seen.add((j, k))
                queue.append((j, k, v))
    return None


def boundary(d, m):
    """Verify the eight incomplete masks by a second count via digit states."""
    lost = {}
    for bits in product("01", repeat=17):
        if ce.walk(m, bits) >= 0:
            continue
        counts = Counter({0: 1})
        for bit in bits:
            out = Counter()
            for i, n in counts.items():
                for a in (0,) if bit == "0" else signs:
                    out[d[i][a] if i >= 0 else -1] += n
            counts = out
        assert sum(counts.values()) == 2 ** bits.count("1")
        lost["".join(bits).replace("1", "s")] = counts[-1]
    assert lost == {
        "s00ssssssssssssss": 104,
        "s0ss000ssssssssss": 8,
        "s0ss0sss0ss0ss0ss": 32,
        "ss0s0ss0s0ssss0ss": 32,
        "ss0ss00ssssssssss": 80,
        "sss00ssssssssssss": 48,
        "sss0ss0s0ss0ss0ss": 16,
        "ssss0s0ssssssssss": 48,
    }
    assert 3**17 - sum(lost.values()) == 129139795
    print("missing at 17", lost)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--export",
        type=Path,
        help="Write the block alternatives and minimized digit and mask graphs",
    )
    args = parser.parse_args()
    states, rows = blocks()
    tries, raw = base.digit_graph(rows)
    d = ce.minimize(raw)
    sets, gap = ce.universal(d)
    m = ce.minimize(sets)
    sizes = (len(rows), tries, len(raw), len(d), len(sets), len(m))
    print("blocks, tries, digit subsets, digits, mask subsets, masks", sizes)
    assert sizes == (11821, 172805, 512947, 5346, 32694, 4047)
    assert gap == "s00" + "s" * 14
    assert sum(r.count(-1) for r in d) == 14
    for gap, limit in enumerate((1, 11, 15, 17, 17), 1):
        assert ce.run_closure(m, gap, limit) and not ce.run_closure(m, gap, limit + 1)
    assert short_runs(d) == "101010110011012011021"
    print("spacing limits and shortest omission for runs through two verified")
    ce.growth(d, (1, 1, 1), "0.99996483606")
    ce.growth(m, (1, 2), "0.99604986777")
    ce.growth(m, (1, 1), "0.99954229081")
    assert ce.partial(d, 16) == (2**16, 3**16, 3**16, F(1))
    assert ce.partial(d, 17) == (131064, 129004995, 129139795, F(127, 128))
    boundary(d, m)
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
