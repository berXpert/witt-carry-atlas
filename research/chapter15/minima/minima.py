"""Read-only verification of two unrestricted minima, using cycle-one responses.

From the Atlas repository root run python3.14 -B research/chapter15/minima/minima.py
Requires Python 3.10+ and research/chapter15/baseline/check_reconstruction.py.
No use of the cycle-two search or its coefficient implementation.
"""
from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Enable assertions")
sys.path.insert(0, str(Path("research/chapter15/baseline").resolve()))
from check_reconstruction import response


def check(p, m, witness):
    rows = [response(p, w) for w in product(range(p), repeat=m)]
    degrees = range(len(rows[0]))

    def frequencies(probes):
        return Counter(tuple(r[d] for d in probes) for r in rows)

    def projections(probes):
        return [len(frequencies(s)) for s in combinations(probes, len(probes)-1)]

    assert len(set(witness)) == len(witness)
    counts = projections(witness)
    print(p, m, "probes", witness, "surviving transcript counts", counts)
    assert counts == [p**m] * len(witness)

    # At q=m+1 every m-projection is bijective, hence all smaller
    # projections are uniform. Enumerate actual degrees without identifying
    # equivalent columns. The graph test is only necessary.
    def uniform(s):
        return max(frequencies(s).values()) == p**(m-len(s))

    balanced = [d for d in degrees if uniform((d,))]
    forward = {d: {e for e in balanced if d < e and uniform((d, e))}
               for d in balanced}

    def cliques(chosen, possible):
        if len(chosen) == m+1:
            yield chosen
            return
        for d in possible:
            yield from cliques(chosen+(d,), possible & forward[d])

    candidates = list(cliques((), set(balanced)))
    print("balanced degrees", len(balanced), "candidate sets", len(candidates))
    assert all(min(projections(s)) < p**m for s in candidates)
    if p == 3:
        assert (m, len(witness), len(candidates)) == (4, 6, 54)
        return

    # Binary m=5 also needs to rule out arbitrary 7-sets. Each mask
    # represents word pairs separated by a degree. Distinct degrees with
    # identical masks are retained. Constant degrees can always be replaced
    # with unused nonconstant degrees without decreasing any distance.
    assert (p, m, len(witness)) == (2, 5, 8)
    pairs = list(combinations(rows, 2))
    masks = [sum((a[d] != b[d]) << k for k, (a, b) in enumerate(pairs))
             for d in degrees]
    masks = sorted(filter(bool, masks), key=int.bit_count, reverse=True)
    assert len(masks) == 56

    def exclude(start, left, zero, one):
        # zero and one record the pairs separated zero times or once.
        # With two degrees left every zero pair must be hit by both.
        # The last degree must then hit the old zero pairs plus all
        # previously single-hit pairs missed by the penultimate degree.
        if left == 2:
            for j in range(start, len(masks)-1):
                a = masks[j]
                if zero & ~a:
                    continue
                need = zero | (one & ~a)
                assert all(need & ~b for b in masks[j+1:])
            return
        for j in range(start, len(masks)+1-left):
            a = masks[j]
            exclude(j+1, left-1, zero & ~a, (one & ~a) | (zero & a))

    exclude(0, 7, (1 << len(pairs))-1, 0)
    print("7-subsets excluded, including pruned families", comb(len(masks), 7))


check(3, 4, (158, 160, 208, 211, 225, 232))
check(2, 5, (27, 28, 31, 45, 46, 53, 56, 57))
print("PASS: q_*(3,4)=6 and q_*(2,5)=8")
