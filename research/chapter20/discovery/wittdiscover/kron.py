"""Fit integer tensor products by changing one pair of digits at a time.

The oracle alone cannot certify the unobserved entries. fit() proposes a model,
leaving an independent check to its caller. Scales are folded into the first
factor. All public digit sequences are ordered most significant first.
"""
from dataclasses import dataclass
from functools import lru_cache
from math import gcd, prod
from operator import index

import numpy as np


def _dot(a, b):
    return sum(x*y for x, y in zip(a, b))


@dataclass(frozen=True)
class Kronecker:
    """A tensor product of integer square matrices with matching digit bases."""
    factors: tuple
    kind = "kronecker"

    def __post_init__(self):
        factors = tuple(tuple(tuple(map(index, row)) for row in block)
                        for block in self.factors)
        if not factors or any(len(b) < 2 or any(len(row) != len(b) for row in b)
                              for b in factors):
            raise ValueError("expected square factors of side at least two")
        object.__setattr__(self, "factors", factors)

    @property
    def radices(self):
        return tuple(map(len, self.factors))

    @property
    def shape(self):
        n = prod(self.radices)
        return n, n

    @property
    def slots(self):
        return sum(r*r for r in self.radices)

    def __getitem__(self, pair):
        i, j = map(index, pair)
        v = 1
        for b in reversed(self.factors):
            i, x = divmod(i, len(b))
            j, y = divmod(j, len(b))
            v *= b[x][y]
        if i or j:
            raise IndexError("Kronecker coordinate out of range")
        return v

    @property
    def T(self):
        return Kronecker(tuple(tuple(zip(*b)) for b in self.factors))

    def __matmul__(self, other):
        if isinstance(other, Kronecker):
            if self.radices != other.radices:
                raise ValueError("products require the same ordered radices")
            return Kronecker(tuple(
                tuple(tuple(_dot(row, col) for col in zip(*b)) for row in a)
                for a, b in zip(self.factors, other.factors)))
        if len(other) != self.shape[0]:
            raise ValueError("wrong vector length")
        values = np.array(list(map(index, other)), dtype=object)
        stride = 1
        for b in reversed(self.factors):
            views = values.reshape(-1, len(b), stride)
            values = np.asarray(b, dtype=object) @ views
            stride *= len(b)
        return values.reshape(-1)

    def apply_factors(self, vectors):
        """Return compact integer vector factors. Their tensor product is A @ v."""
        factors = tuple(tuple(map(index, v)) for v in vectors)
        if tuple(map(len, factors)) != self.radices:
            raise ValueError("expected a vector for each ordered radix")
        return tuple(tuple(_dot(row, v) for row in b)
                     for b, v in zip(self.factors, factors))


def _build(get, anchor, radices):
    """Recover primitive factors from slices. Input radices run low to high."""
    i, j = anchor
    scale = get(i, j)
    stride = 1
    blocks = []
    for r in radices:
        x, y = i // stride % r, j // stride % r
        slab = tuple(tuple(get(i+(u-x)*stride, j+(v-y)*stride) for v in range(r))
                     for u in range(r))
        common = gcd(*(value for row in slab for value in row))
        # Each pivot must divide the remaining scale in any integer product.
        pivot = slab[x][y] // common
        scale, remainder = divmod(scale, pivot)
        if remainder:
            return None
        blocks.append(tuple(tuple(value // common for value in row) for row in slab))
        stride *= r
    blocks[-1] = tuple(tuple(scale*v for v in row) for row in blocks[-1])
    return Kronecker(tuple(reversed(blocks)))


def _matches(model, get, anchor):
    """Mix multiple digits, including probes within the proposed support."""
    if model is None:
        return False
    n = model.shape[0]
    checks = [(0, 0), (n-1, n-1), (0, n-1), (n-1, 0),
              (n//3, 2*n//3), (n//5, n//7)]
    i, j = anchor
    for turn in range(3):
        u = v = 0
        stride = n
        for k, block in enumerate(model.factors):
            r = len(block)
            stride //= r
            x, y = i // stride % r, j // stride % r
            alt = [(a, b) for a in range(r) for b in range(r)
                   if block[a][b] and (a, b) != (x, y)]
            if alt and (turn == 0 or k % 2 == turn-1):
                x, y = alt[(k+turn) % len(alt)]
            u, v = r*u+x, r*v+y
        checks.append((u, v))
    return all(get(*p) == model[p] for p in checks)


def _changes(i, j, stride, r, full):
    x, y = i // stride % r, j // stride % r
    digits = ([(a, b) for a in range(r) for b in range(r) if (a, b) != (x, y)]
              if full else [((x+1) % r, y), (x, (y+1) % r), ((x+1) % r, (y+1) % r)])
    return [((a-x)*stride, (b-y)*stride) for a, b in digits]


def _boundary(get, anchor, stride, r, d):
    """At a product cut every anchored 2x2 minor of the reshaping vanishes."""
    i, j = anchor
    pivot = get(i, j)
    full = r*d <= 6
    low = _changes(i, j, stride, r, full)
    high = _changes(i, j, stride*r, d, full)
    for a, b in low:
        for c, e in high:
            if pivot*get(i+a+c, j+b+e) != get(i+a, j+b)*get(i+c, j+e):
                return False
    return True


def _refine(n, get, anchor):
    """Greedily resolve reordered primes or larger local blocks up to radix 9."""
    radices = []
    stride = 1
    while stride < n:
        remaining = n // stride
        for r in range(2, min(9, remaining)+1):
            if remaining % r:
                continue
            q = remaining // r
            if q == 1:
                break
            if all(_boundary(get, anchor, stride, r, d)
                   for d in (2, 3, 5, 7) if q % d == 0):
                break
        else:
            return None
        radices.append(r)
        stride *= r
    if len(radices) < 2:
        return None
    return _build(get, anchor, radices)


def fit(n, get, anchors):
    """Propose a Kronecker model from scalar probes, or None.

    Search dimensions with prime divisors at most seven. Try the sorted
    prime layout first, then test adjacent digit cuts for radices 2..9.
    A nonzero anchor must appear in anchors. Sparse interactions and
    competing cuts can fool these tests. Exceptions from get propagate.
    """
    n = index(n)
    if n < 1:
        raise ValueError("expected a positive dimension")
    q = n
    radices = []
    for p in (2, 3, 5, 7):
        while q % p == 0:
            q //= p
            radices.append(p)
    if q != 1 or len(radices) < 2:
        return None

    @lru_cache(maxsize=None)
    def read(i, j):
        return index(get(i, j))

    for i, j in anchors:
        i, j = index(i), index(j)
        if not (0 <= i < n and 0 <= j < n):
            raise IndexError("anchor out of range")
        if read(i, j):
            break
    else:
        return None
    anchor = (i, j)
    first = _build(read, anchor, radices)
    if _matches(first, read, anchor):
        # A zero in an unrelated digit can hide every disagreement in a
        # global probe. Also test up to four isolated adjacent digit cuts.
        cuts = sorted({j*(len(radices)-2)//3 for j in range(4)})
        if all(_boundary(read, anchor, prod(radices[:k]), radices[k], radices[k+1])
               for k in cuts):
            return first
    final = _refine(n, read, anchor)
    return final if _matches(final, read, anchor) else None
