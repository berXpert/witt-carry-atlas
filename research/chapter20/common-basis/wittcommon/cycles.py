"""Find a common Fourier layout with individually signed cycle symmetries.

Requires the optional wittbasis 0.1.0 backend only when discovery is called.
A matrix obeys A[p(i), p**s(j)] == A[i,j] for s=+1 or -1. Each matrix
chooses its sign independently, so shared coordinates need not imply commuting
operators. Full scans verify the discrete symmetry before numerical FFTs.
"""
from dataclasses import dataclass
from itertools import combinations, islice
from operator import index

import numpy as np


def _inputs(matrices):
    arrays = tuple(np.asarray(a) for a in matrices)
    if len(arrays) < 2:
        raise ValueError("expected at least two matrices")
    shape = arrays[0].shape
    if len(shape) != 2 or shape[0] != shape[1] or shape[0] < 2:
        raise ValueError("expected square matrices of side >= 2")
    for a in arrays:
        if a.shape != shape:
            raise ValueError("matrix sizes differ")
        if a.dtype.kind not in "biuf" or (a.dtype.kind == "f" and a.itemsize > 8):
            raise TypeError("expected real entries representable as float64")
        if a.dtype.kind in "iu" and (int(a.max()) > 2**53 or int(a.min()) < -2**53):
            raise ValueError("integer too large for float64")
        if a.dtype.kind == "f" and not np.isfinite(a).all():
            raise ValueError("nonfinite entries")
    return arrays


def _edges(arrays, column, degree):
    """Intersect entry colors in tiles, keeping only the matching neighbors."""
    n = len(arrays[0])
    result = np.empty((n, degree), dtype=np.intp)
    step = max(1, 262144//n)
    # Check the first few rows cheaply before scanning whole tiles.
    start = 0
    while start < n:
        end = start + (4 if not start else step)
        rows = slice(start, end)
        hits = arrays[0][rows] == arrays[0][0, column]
        for a in arrays[1:]:
            hits &= a[rows] == a[0, column]
        if not np.all(hits.sum(axis=1) == degree):
            return None
        result[rows] = np.nonzero(hits)[1].reshape(-1, degree)
        start = end
    return result


def _joint(arrays, ids, backend):
    # A tuple occurring once per row defines a directed edge. On a hidden
    # circle it acts as a shift for differences and a reflection for sums.
    # Pairing two reflections then yields a shift. Degree two can expose
    # undirected neighbors. These are proposals only, checked on all members.
    row = np.column_stack([a[0] for a in arrays])
    _, cols, counts = np.unique(row, axis=0, return_index=True, return_counts=True)
    mirror = None
    for j in cols[counts == 1][:16]:
        edges = _edges(arrays, j, 1)
        if edges is None:
            continue
        p = edges[:, 0]
        if np.array_equal(p, ids) or not np.all(np.bincount(p, minlength=len(p)) == 1):
            continue
        if np.array_equal(p[p], ids):
            if mirror is None:
                mirror = p
            else:
                yield p[mirror], "joint reflections"
        else:
            yield p, "joint directed edges"
    for j in cols[counts == 2][:16]:
        edges = _edges(arrays, j, 2)
        if edges is not None:
            p = backend._tour(edges)
            if p is not None:
                yield p, "joint undirected cycle"
            if mirror is not None:
                p = backend._tour(mirror[edges])
                if p is not None:
                    yield p, "joint reflected cycle"


def _candidates(arrays, ids, backend):
    yield from backend.affine(ids)
    yield from _joint(arrays, ids, backend)
    # Mixed signs may obscure the joint color of the full family. Propose
    # a layout on pairs, still verifying the entire family before accepting.
    if len(arrays) > 2:
        for pair in islice(combinations(arrays, 2), 16):
            yield from _joint(pair, ids, backend)
    for a in arrays:
        yield from backend._anonymous(a, ids)


@dataclass(frozen=True, eq=False)
class CycleFamily:
    """One shared ordering. Each member is a compatible wittbasis.Cyclic."""
    members: tuple
    kind = "cycle-fft"

    @property
    def permutation(self):
        return self.members[0].layout.permutation

    @property
    def label(self):
        return self.members[0].label

    @property
    def signs(self):
        return tuple(a.sign for a in self.members)

    @property
    def widths(self):
        return tuple(w for w, count in self.members[0].widths.items() for _ in range(count))

    @property
    def slots(self):
        """Complex coefficient count, excluding shared layout and scratch space."""
        return sum(a.slots for a in self.members)

    def to_basis(self, x):
        return self.members[0].to_basis(x)

    def from_basis(self, x):
        return self.members[0].from_basis(x)

    def _member(self, i):
        i = index(i)
        if not 0 <= i < len(self.members):
            raise IndexError("matrix index out of range")
        return self.members[i]

    def apply(self, i, x):
        return self._member(i) @ x

    def compose(self, indices):
        """Return the implicit product in written order, ready for reuse."""
        it = iter(indices)
        try:
            first = next(it)
        except StopIteration:
            return self.members[0] ** 0
        result = self._member(first)
        for i in it:
            result = result @ self._member(i)
        return result

    def product(self, indices, x):
        """Apply A[i0] @ ... @ A[ik] @ x with one pair of transforms."""
        v = self.to_basis(x)
        for i in reversed(tuple(indices)):
            v = self._member(i).apply_basis(v)
        y = self.from_basis(v)
        return y if np.iscomplexobj(x) else y.real.copy()


def discover(matrices):
    """Return a verified CycleFamily or None if the bounded search fails.

    Tries affine maps, joint colors across the family, the first 16 pairs
    and individual colors. Tests at most 16 first-row colors of degrees
    one and two per group. Requires <=128 cycles and at most n*n/2 complex
    coefficients per member. Input symmetry equality is exact. Evaluation
    uses float64 / complex128 arithmetic.
    """
    from wittbasis import symmetry
    from wittbasis.cycles import Layout

    arrays = _inputs(matrices)
    n = len(arrays[0])
    ids = np.arange(n)
    probes = np.unique(np.r_[ids[:6], np.linspace(0, n-1, 13, dtype=np.intp)])
    pilots = [a[np.ix_(probes, probes)] for a in arrays]
    best, cost = None, n*n//2+1
    for p, label in _candidates(arrays, ids, symmetry):
        candidate_cost = symmetry._cost(p)
        if candidate_cost >= cost:
            continue
        inverse = np.empty_like(ids)
        inverse[p] = ids
        options = [[(s,q) for s,q in ((1,p), (-1,inverse))
                    if np.array_equal(pilot, a[np.ix_(p[probes], q[probes])])]
                   for pilot, a in zip(pilots, arrays)]
        if any(not option for option in options):
            continue
        signs = []
        for a, option in zip(arrays, options):
            sign = next((s for s,q in option if symmetry._verify(a,p,q,s)), None)
            if sign is None:
                break
            signs.append(sign)
        else:
            layout = Layout(p)
            if len(layout.cycles) <= 128:
                best, cost = (layout, label, signs), candidate_cost
                if cost == n:
                    break
    if best is None:
        return None
    layout, label, signs = best
    return CycleFamily(tuple(layout.encode(lambda rows,j: a[rows,j], s, label, "verified")
                             for a,s in zip(arrays, signs)))
