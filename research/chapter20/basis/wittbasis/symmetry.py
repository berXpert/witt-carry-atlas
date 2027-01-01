"""Propose cyclic coordinate changes, then verify the entire intertwining law.

If A[p(i), p**s(j)] = A[i,j] for s in {+1,-1}, each pair of p-cycles
of lengths r,t has gcd(r,t) orbits of entries. Thus the total over pairs
is an exact score for candidate permutations of either sign. It is also
the number of allowed frequency couplings before incidental zeros.
"""
from collections import Counter
from math import gcd

import numpy as np


_TILE = 262144
_COLORS = 16


def _cost(p):
    """Count pair orbits in linear work. Distinct cycle lengths sum to at most n."""
    seen = bytearray(len(p))
    hist = Counter()
    nxt = p.tolist()
    for i in range(len(p)):
        if seen[i]:
            continue
        size = 0
        while not seen[i]:
            seen[i] = 1
            size += 1
            i = nxt[i]
        hist[size] += 1
    return sum(gcd(r, t)*u*v for r, u in hist.items() for t, v in hist.items())


def _tiles(n):
    width = max(1, _TILE//n)
    for i in range(0, n, width):
        yield slice(i, i+width)


def _verify(a, p, q, sign):
    """q is p for sign +1, or its inverse for sign -1."""
    n = len(a)
    # Small affine steps give contiguous runs of strided views, avoiding
    # advanced-index gathers. For sign -1 compare A[p(i),j] to A[i,p(j)].
    step = int((p[1] - p[0]) % n)
    diff = np.diff(p)
    if step <= 13 and np.all((diff == step) | (diff == step-n)):
        cuts = [0, *(np.flatnonzero(diff < 0)+1), n]
        runs = [(slice(lo, hi),slice(p[lo],p[hi-1]+1,step))
                for lo, hi in zip(cuts,cuts[1:])]
        width = max(1, _TILE//n)
        for lo, hi in zip(cuts,cuts[1:]):
            for i in range(lo, hi,width):
                end = min(hi,i+width)
                rows = slice(i,end)
                perm = slice(p[i],p[end-1]+1,step)
                if a.dtype.kind == "f" and not np.isfinite(a[rows]).all():
                    return False
                for x, y in runs:
                    if sign == -1:
                        x, y = y, x
                    if not np.array_equal(a[rows,x], a[perm,y]):
                        return False
        return True
    for rows in _tiles(n):
        tile = a[rows]
        if a.dtype.kind == "f" and not np.isfinite(tile).all():
            return False
        if not np.array_equal(tile, a[np.ix_(p[rows], q)]):
            return False
    return True


def _neighbors(a, color, degree):
    """Column labels of all occurrences, given a constant small row degree."""
    out = np.empty((len(a), degree), dtype=np.intp)
    for rows in _tiles(len(a)):
        hits = a[rows] == color
        if not np.all(hits.sum(axis=1) == degree):
            return None
        out[rows] = np.nonzero(hits)[1].reshape(-1, degree)
    return out


def _tour(edges):
    """Orient a single spanning undirected cycle. Reject disconnected graphs."""
    n = len(edges)
    seen = bytearray(n)
    prev, cur = -1, 0
    nxt = np.empty(n, dtype=np.intp)
    for _ in range(n):
        if seen[cur]:
            return None
        seen[cur] = 1
        x, y = edges[cur]
        if prev == -1 or prev == y:
            dest = x
        elif prev == x:
            dest = y
        else:
            return None
        nxt[cur] = dest
        prev, cur = cur, dest
    if cur == 0 and prev == edges[0, 1]:
        return nxt
    return None


def _anonymous(a, ids):
    """Learn generators from anonymous edge colors, with a bounded search.

    In a shuffled circulant a value occurring once per row defines a
    permutation. It shifts by one fixed offset in the unknown coordinates.
    Two opposite offsets sharing a value can define an undirected cycle.
    In a shuffled sum kernel, unique colors instead give reflections. Two
    reflections compose to a shift. Reflecting a pair of edges can likewise
    turn it into a pair of opposite offsets.
    """
    n = len(a)
    ordered = np.sort(a[0])
    if any(not np.array_equal(ordered, np.sort(a[i])) for i in (1, n//2, n-1)):
        return
    values, counts = np.unique(ordered, return_counts=True)
    mirror = None
    for color in values[counts == 1][:_COLORS]:
        cols = _neighbors(a, color, 1)
        if cols is None:
            continue
        p = cols[:, 0].copy()
        if not np.all(np.bincount(p, minlength=n) == 1) or np.array_equal(p, ids):
            continue
        if np.array_equal(p[p], ids):
            if mirror is None:
                mirror = p
            else:
                yield p[mirror], "paired reflections"
        else:
            yield p, "directed edges"
    for color in values[counts == 2][:_COLORS]:
        edges = _neighbors(a, color, 2)
        if edges is None:
            continue
        p = _tour(edges)
        if p is not None:
            yield p, "undirected cycle"
        if mirror is not None:
            p = _tour(mirror[edges])
            if p is not None:
                yield p, "reflected cycle"


def affine(ids):
    n = len(ids)
    yield (ids+1) % n, "shift"
    for offset in (0, 1):
        for k in (2, 3, 5, 7, 11, 13):
            if k < n and gcd(k,n) == 1:
                yield (k*ids+offset) % n, f"affine({k},{offset})"


def _candidates(a, ids):
    yield from affine(ids)
    yield from _anonymous(a, ids)


def find(a):
    """Return (p, sign, description) for an exactly checked symmetry, else None.

    For a real square array, p is a nonidentity permutation vector and
    a[p[i], p**sign[j]] == a[i,j] at every entry, interpreting a negative
    sign as inverse permutation. No rounding or numerical tolerance is used.
    Pilot entries can only reject. No permutation is returned before a full
    scan. Search is limited to small affine maps and up to 16 colors of
    each of two small degrees. Failure does not prove absence of symmetry.
    """
    a = np.asarray(a)
    if a.ndim != 2 or a.shape[0] != a.shape[1]:
        raise ValueError("expected a square matrix")
    if a.dtype.kind not in "biuf":
        raise TypeError("expected a real numeric array")
    n = len(a)
    if n < 2:
        return None
    ids = np.arange(n, dtype=np.intp)
    probe = np.unique(np.r_[ids[:6], np.linspace(0, n-1, 13, dtype=np.intp)])
    original = a[np.ix_(probe, probe)]
    best, cost = None, n*n
    for p, label in _candidates(a, ids):
        inv = np.empty_like(p)
        inv[p] = ids
        candidate_cost = None
        for sign, q in ((1,p), (-1,inv)):
            if not np.array_equal(original, a[np.ix_(p[probe], q[probe])]):
                continue
            if candidate_cost is None:
                candidate_cost = _cost(p)
            if candidate_cost >= cost:
                break
            if _verify(a, p, q, sign):
                best, cost = (p, sign, label), candidate_cost
                if cost == n:
                    return best
                break
    return best
