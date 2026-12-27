"""One known loss among the Chapter 15 pivots, then one fresh coefficient."""
from collections import defaultdict
from pathlib import Path
import sys

chapter = Path(__file__).resolve().parents[2] / "chapter15"
sys.path.insert(0, str(chapter / "boundsreview"))
sys.path.insert(0, str(chapter / "erasure"))
from coefficients import ghosts, indices, responses
from windows import verify_return


def legal_columns(rows, pivots, erased, p):
    """Group by all surviving pivot values. Require injectivity on each fiber."""
    fibers = defaultdict(list)
    remaining = tuple(d for d in pivots if d != erased)
    for row in rows:
        fibers[tuple(row[d] for d in remaining)].append(row)
    assert len(fibers) == p**len(remaining)
    choices = set(range(len(rows[0]))) - set(pivots)
    legal = {}
    for x, fiber in fibers.items():
        assert len(fiber) == p and len({r[erased] for r in fiber}) == p
        legal[x] = {d for d in choices if len({r[d] for r in fiber}) == p}
    return remaining, legal


def policy(rows, pivots, erased, p):
    keys, legal = legal_columns(rows, pivots, erased, p)
    shared = set.intersection(*legal.values())
    if shared:
        return None, [min(shared)]
    for j, key in enumerate(keys):
        options = [set.intersection(*(s for x, s in legal.items() if x[j] == v))
                   for v in range(p)]
        if all(options):
            return key, [min(s) for s in options]
    raise AssertionError("one surviving value did not suffice")


def small_cases():
    for p, m in [(2, 3), (3, 1), (3, 2), (2, 6)]:
        ds = indices(p, m)
        rows = list(responses(p, m).values())
        for erased in ds:
            key, menu = policy(rows, ds, erased, p)
            print("full", p, m, "lost", erased, "selector", key, "read", menu)
            if (p, m, erased) == (2, 6, 119):
                assert key == 120 and menu == [82, 103]
            else:
                assert key is None


def prefixes(p, t, start, period):
    # These states subtract the zero-prefix response, a known constant per degree.
    ds, states = verify_return(p, t, start, period)
    exceptions = defaultdict(list)
    for n in range(t+1, start+period+1):
        for erased in ds:
            selector, menu = policy(states[n], ds, erased, p)
            if selector is not None:
                exceptions[erased, selector].append(n)
    print("offsets (lost, selector) and levels", dict(exceptions))
    if p == 3:
        assert exceptions == {(0, 4): [7], (4, 0): list(range(11, 203, 27))}
    else:
        assert exceptions == {(1, 0): [7, 27, 43, 51, 59],
                              (0, 1): [12, 16, 17, 28, 32, 33, 44, 48, 60, 64],
                              (4, 0): list(range(12, 65, 8))}


def first_slot(p):
    # m=p. Degree D_1-s in ordinary coordinates has reversal index 1+n(p-1)+s.
    n, width = p+1, (p-1)**2
    start = 1+n*(p-1)
    rows = [r[start:] for k, _, r in ghosts(p, n, 1, start+width) if k == n]
    assert len(rows) == p and all(len(r) == width for r in rows)
    sizes = [len(set(col)) for col in zip(*rows)]
    assert sizes[0] == p
    offsets = [i for i in range(1, width) if sizes[i] == p]
    print("p=m", p, "best image", max(sizes[1:]), "permutation offsets", offsets)
    if p == 13:
        assert not offsets and max(sizes[1:]) == sizes[88] == 11
    else:
        assert offsets


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    small_cases()
    prefixes(2, 4, 32, 32)
    prefixes(3, 3, 40, 162)
    for prime in (5, 7, 11, 13):
        first_slot(prime)
