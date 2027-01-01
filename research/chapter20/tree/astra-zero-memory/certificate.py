"""Exact counting certificates. Run normally, with assertions enabled.

The arithmetic justification of the generated language is in arithmetic.md.
The old graph and the ghost census are not inputs to any inequality here.
"""

import argparse
import json
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path

from returns import graph


def unit(rows):
    """Expand each local prefix code into a digit trie, merging shared prefixes."""
    res = [None] * len(rows)
    for i, row in enumerate(rows):
        tree = {"": i}
        for word, target in row.items():
            for k in range(1, len(word)):
                if word[:k] not in tree:
                    tree[word[:k]] = len(res)
                    res.append(None)
            assert word not in tree
            tree[word] = target
        for word, j in tree.items():
            if word not in row:
                res[j] = tuple(tree.get(word + a, -1) for a in "012")
    assert all(r and max(r) >= 0 for r in res)
    return res


def minimize(rows):
    """Partition refinement with an absorbing forbidden state -1. Start at 0."""
    code = [0] * len(rows) + [-1]
    while True:
        ix, result, new = {}, [], []
        for row in rows:
            signature = tuple(code[j] for j in row)
            if signature not in ix:
                ix[signature] = len(result)
                result.append(signature)
            new.append(ix[signature])
        if new == code[:-1]:
            return result
        code = new + [-1]


def universal(rows):
    """The subset state contains ALL assignments, including the test for -1."""
    start = frozenset([0])
    states, keys, words, result = [start], {start: 0}, [""], []
    first_gap = None
    for i, state in enumerate(states):
        row = []
        for label, choices in [("0", (0,)), ("s", (1, 2))]:
            target = frozenset(rows[j][d] for j in state for d in choices)
            if -1 in target:
                row.append(-1)
                if first_gap is None:
                    first_gap = words[i] + label
            else:
                if target not in keys:
                    keys[target] = len(states)
                    states.append(target)
                    words.append(words[i] + label)
                row.append(keys[target])
        result.append(tuple(row))
    return result, first_gap


def walk(rows, word, i=0):
    for a in word:
        if i == -1:
            break
        i = rows[i][int(a)]
    return i


def run_closure(rows, gap, limit):
    """Close the entry under one extra zero or j signs and gap zeros."""
    states = [0]
    for i in states:
        for j in range(limit + 1):
            t = walk(rows, "1" * j + "0" * (gap if j else 1), i)
            if t < 0:
                return False
            if t not in states:
                states.append(t)
    return True


def log_bounds(x, terms=40):
    """Rational lower and upper bounds for ln(x), 1 <= x <= 3."""
    assert 1 <= x <= 3
    z = (F(x) - 1) / (x + 1)
    y = z
    total = F(0)
    for k in range(terms):
        total += 2 * y / (2 * k + 1)
        y *= z * z
    return total, total + 2 * y / ((2 * terms + 1) * (1 - z * z))


def growth(rows, weights, target):
    """Verify the cylinder flow in every row. Upper ratios describe the graph."""
    v = [1] * len(rows)
    for i in range(201):
        w = [sum(m * v[j] for m, j in zip(weights, r) if j >= 0) for r in rows]
        assert min(w) > 0
        if i == 200:
            lo = min(F(y, x) for y, x in zip(w, v))
            hi = max(F(y, x) for y, x in zip(w, v))
            # Reduce the rational before taking powers in the log expansion.
            scale = 10**14
            lower = F(int(lo * scale), scale)
            upper = F(int(hi * scale) + 1, scale)
            assert lower <= lo <= hi < upper
            assert log_bounds(lower)[0] > F(target) * log_bounds(sum(weights))[1]
            print(
                f"weights {weights}, growth in [{float(lower):.14f}, {float(upper):.14f}), exponent > {target}"
            )
        v = w


def partial(rows, n):
    """Exact assignment counts by mask. A killed word never re-enters."""
    full = mass = accepted = 0
    least = (F(2), "")

    def visit(mask, counts, possible):
        nonlocal full, mass, accepted, least
        if len(mask) == n:
            live = sum(counts.values())
            assert 0 <= live <= possible
            if live == possible:
                full += 1
                mass += live
            accepted += live
            least = min(least, (F(live, possible), mask))
            return
        for label, digits in [("0", [0]), ("s", [1, 2])]:
            nxt = defaultdict(int)
            for j, m in counts.items():
                for a in digits:
                    k = rows[j][a]
                    if k >= 0:
                        nxt[k] += m
            visit(mask + label, nxt, possible * len(digits))

    visit("", {0: 1}, 1)
    print(
        f"length {n}, {full} full masks covering {mass} words, {accepted} total words, minimum {least}"
    )
    return full, mass, accepted, least[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--export",
        type=Path,
        help="write full block labels, sample histories and digit tables to JSON",
    )
    args = parser.parse_args()
    states, rows, paths = graph()
    raw = unit(rows)
    digits = minimize(raw)
    powerset, gap = universal(digits)
    masks = minimize(powerset)
    sizes = tuple(map(len, (rows, raw, digits, powerset, masks)))
    print("states (blocks, tries, digits, subsets, masks)", sizes)
    assert sizes == (11718, 46571, 2162, 2284, 734)
    assert gap == "ss0ss0ssssss"
    assert walk(digits, "1101010110101") >= 0
    assert walk(digits, "1010220010110101") < 0
    for spacing, limit in enumerate([1, 9, 11, 11], 1):
        assert run_closure(masks, spacing, limit)
        assert not run_closure(masks, spacing, limit + 1)
    print("first omitted mask", gap, ". Run limits by spacing 1 to 4 verified.")
    growth(digits, (1, 1, 1), "0.99978430171")
    growth(masks, (1, 1), "0.99795049050")
    growth(masks, (1, 2), "0.98970476151")
    assert partial(digits, 15) == (32665, 13859435, 14339591, F(15, 16))
    if args.export:
        args.export.write_text(
            json.dumps(
                {
                    "entry": 0,
                    "forbidden": -1,
                    "labels": states,
                    "examples": paths,
                    "blocks": rows,
                    "tries": raw,
                    "digits": digits,
                    "masks": masks,
                },
                separators=(",", ":"),
            )
            + "\n"
        )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions to check the certificate")
    main()
