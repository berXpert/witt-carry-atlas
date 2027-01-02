"""Exact supplementary keys for the Chapter 20 four-trit tables."""
from collections import Counter
import csv
from itertools import combinations, combinations_with_replacement
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parents[2] / "data"
X = range(81)
PARTNERS = range(2, 81)


def groups(h):
    """Reconstruct equality of labeled futures through h via directed witnesses."""
    assert 0 <= h <= 10
    with (DATA / "pairs.csv").open() as f:
        split = {(int(r["source"]), int(r["target"])): len(r["first_counterexample"]) or 11
                 for r in csv.DictReader(f)}
    peers = [tuple(y for y in X if min(split[x, y], split[y, x]) > h) for x in X]
    cells = sorted(set(peers))
    assert sum(map(len, cells)) == 81
    return cells


def policy(rows, cells):
    """Both sides know the cell. Map x to its local row ID and store a decoder."""
    ids = [None] * 81
    tables = {}
    for cell in cells:
        reps = {}
        for x in cell:
            ids[x] = reps.setdefault(tuple(rows[x]), len(reps))
        tables[cell[0]] = tuple(reps)
        assert all(tables[cell[0]][ids[x]] == tuple(rows[x]) for x in cell)
    states = max(map(len, tables.values()))
    return states, ids, tables


def pair_masks(matrix, cells):
    """A bit denotes one unordered pair still tied by the supplied class."""
    pairs, masks = [], []
    for cell in cells:
        start = len(pairs)
        pairs.extend(combinations(cell, 2))
        if len(pairs) > start:
            masks.append((1 << len(pairs)) - (1 << start))
    eq = [sum(1 << k for k, (x, y) in enumerate(pairs) if matrix[x, p] == matrix[y, p])
          for p in X]
    return eq, masks


def menu(matrix, cells):
    """Class chooses a triple. Compute the minimum number of distinct triples."""
    eq, masks = pair_masks(matrix, cells)
    full = (1 << len(masks)) - 1
    options = {}
    for a, b, c in combinations(PARTNERS, 3):
        left = eq[a] & eq[b] & eq[c]
        covered = sum(1 << i for i, ties in enumerate(masks) if not left & ties)
        if covered == full:
            return [(a, b, c)]
        options.setdefault(covered, (a, b, c))
    # A triple covering fewer whole classes than another is dispensable.
    maximal = []
    for covered in sorted(options, key=lambda x: -bin(x).count("1")):
        if all(covered & ~v for v in maximal):
            maximal.append(covered)
    for a, b in combinations(maximal, 2):
        if a | b == full:
            return [options[a], options[b]]
    for a, b, c in combinations(maximal, 3):
        if a | b | c == full:
            return [options[a], options[b], options[c]]
    raise AssertionError("Need larger menu")


def check_tags():
    digits = np.arange(81)[:, None] // (3 ** np.arange(4)) % 3
    a, b, c, d = digits.T
    tags = [
        (b-d + (a+c)*(a+c+d), -a+c-d + c*c),
        (a-c+d, b-d + (c-d)*(a+c+d)),
    ]
    for h, tag in enumerate(tags, 2):
        code = np.stack(tag, axis=1) % 3
        assert all(len({tuple(code[x]) for x in g}) == len(g) for g in groups(h))
    assert sum(len(g) - len({tuple(code[x]) for x in g}) for g in groups(2)) == 4

    linear = digits @ digits.T % 3  # all 81 linear forms, one per column
    x, y = zip(*(pair for g in groups(10) for pair in combinations(g, 2)))
    same = (linear[list(x)] == linear[list(y)]).astype(np.int64)
    assert (same.T @ same).min() == 1
    # Normalize a nonzero linear form to first nonzero coefficient one.
    forms = [i for i in range(1, 81) if next(t for t in digits[i] if t) == 1]
    assert len(forms) == 40
    cells = groups(2)
    candidates = []
    for f in forms:
        if any(max(Counter(linear[list(g), f]).values()) > 3 for g in cells):
            continue
        candidates.append(f)
        x, y = map(list, zip(*[(x, y) for g in cells for x, y in combinations(g, 2)
                               if linear[x, f] == linear[y, f]]))
        diff = linear[x] - linear[y]
        assert len(x) == 47
        for i, j in combinations_with_replacement(forms, 2):
            z = linear[:, i] * linear[:, j]
            tied = (diff + (z[x] - z[y])[:, None]) % 3 == 0
            assert tied.any(axis=0).all()
    assert len(candidates) == 2
    print("shared two-trit tags: depth 2 needs two products, depths 3..10 need one")


def replay():
    for name in ["81", "7000"]:
        matrix = np.loadtxt(DATA / (name + ".csv"), delimiter=",", dtype=np.int64)
        print(name, "states for all partners, multiples of 3/9/27, siblings 8/35/62")
        for h in [0, 1, 2, 3, 8, 9, 10]:
            cells = groups(h)
            columns = [list(range(2, 81))] + [list(range(q, 81, q)) for q in (3, 9, 27)]
            states = [policy(matrix[:, p], cells)[0] for p in columns + [[8, 35, 62]]]
            assert states[0] == max(map(len, cells))
            print(h, *states)
            if h in (2, 3, 8, 9):
                choices = menu(matrix, cells)
                assert len(choices) == (3 if h == 2 else 2 if h == 3 or
                                        (name == "81" and h == 8) else 1)
                assert all(any(len({tuple(matrix[x, list(ps)]) for x in g}) == len(g)
                               for ps in choices) for g in cells)
                print("  minimum triple menu", choices)
            if h == 2:
                eq, masks = pair_masks(matrix, cells)
                fixed = (10, 23, 68, 73) if name == "81" else (2, 4, 8, 34, 51)
                tied = sum(masks)
                for p in fixed:
                    tied &= eq[p]
                assert not tied
                if name == "7000":
                    assert all(eq[a] & eq[b] & eq[c] & eq[d]
                               for a, b, c, d in combinations(PARTNERS, 4))
        if name == "7000":
            assert len(menu(matrix, groups(7))) == 2
    check_tags()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    replay()
