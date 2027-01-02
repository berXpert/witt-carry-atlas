"""Sparse contraction across two different keys of the same Chapter 20 word."""
from copy import copy

import numpy as np

from .axes import integer, vector
from .words import Words


MAX_RESIDUAL = 10


def _length(length, depth, modulus):
    """Return an equivalent length for joint counts, not for the outside keys.

    On pairs with fixed first difference r, use one slope and the difference
    divided by z**r. Degree-i trits have weight i and each letter changes one
    only by terms of lower weight. The four simultaneous pullbacks sum to
    I plus a strict weight decrease mod 3. Maximum weight is at most
    m(m+1)+(m-1)m = 2m**2, since trit exponents need only be 0,1,2.
    Thus raising to a power of three above that bound gives I mod 3.
    Each extra cubing lifts one trit of precision.
    """
    residue = length
    if modulus is not None:
        unit = modulus
        while unit % 3 == 0:
            unit //= 3
        if unit == 1:
            period = 1
            while period <= 2 * depth**2:
                period *= 3
            residue %= period * (modulus // 3)
    if residue > MAX_RESIDUAL:
        raise ValueError(
            f"cross-orientation contraction requires residual length {residue}, "
            f"above the limit {MAX_RESIDUAL}. Only moduli 3**h admit the "
            "pair-period reduction. Aligned keys avoid this enumeration."
        )
    return residue


class Bridge:
    """Joint counts U_left.T @ U_right for an unweighted middle word.

    Stores sorted packed (row, column) keys and positive multiplicities.
    Compilation enumerates 4**residual_length words, never a bins-by-bins
    table. A transpose shares the sparse representation. Counts and products
    are exact for integers, optionally reduced modulo an integer >= 2.
    """

    def __init__(self, left, right, modulus=None):
        if not isinstance(left, Words) or not isinstance(right, Words):
            raise TypeError("a bridge needs two Words spaces")
        if (left.length, left.depth) != (right.length, right.depth):
            raise ValueError("middle words need the same length and depth")
        if left.side == right.side:
            raise ValueError("use diagonal bin masses for matching orientations")
        if modulus is not None:
            modulus = integer(modulus, "modulus")
            if modulus < 2:
                raise ValueError("modulus must be at least 2")
        r = _length(left.length, left.depth, modulus)
        self.left, self.right = left, right
        self.modulus = modulus
        self.residual_length = r
        self._transposed = False
        if r == 0:
            # Only the empty middle word, with two zero keys.
            ids, values = np.array([0], dtype=np.int64), np.array([1])
        else:
            if r != left.length:
                left = Words(r, left.depth, left.side)
                right = Words(r, right.depth, right.side)
            # At depth 12 the packed key needs 39 bits.
            ids = left.keys().astype(np.int64)
            ids *= left.bins
            ids += right.keys()
            ids, values = np.unique(ids, return_counts=True)
            if modulus is not None and modulus <= 4**r:
                values %= modulus
                keep = values != 0
                ids, values = ids[keep], values[keep]
        self._ids = ids
        self._values = values.astype(np.int32)  # at most 4**10
        self._ids.flags.writeable = self._values.flags.writeable = False

    @property
    def nnz(self):
        return self._ids.size

    @property
    def T(self):
        result = copy(self)
        result.left, result.right = self.right, self.left
        result._transposed = not self._transposed
        return result

    def entry(self, x, y):
        x, y = integer(x, "row key"), integer(y, "column key")
        n = self.left.bins
        if not 0 <= x < n or not 0 <= y < n:
            raise IndexError("key outside the bridge")
        if self._transposed:
            x, y = y, x
        code = x*n + y
        i = self._ids.searchsorted(code)
        return int(self._values[i]) if i < self.nnz and self._ids[i] == code else 0

    def power_core(self, exponent, limit=96):
        """Find a small exact middle for B**exponent, or return None.

        A vertex t steps from both ends of a walk has paths of length t
        arriving and departing. Keep only such vertices in the middle,
        leaving t original factors at each end. Test up to 32 steps.
        """
        n = self.left.bins
        x, y = np.divmod(self._ids, n)
        arrived = departed = np.ones(n, dtype=bool)
        candidate = None
        for t in range(1, min(exponent, 32) + 1):
            a, d = np.zeros(n, bool), np.zeros(n, bool)
            a[y[arrived[x]]] = True
            d[x[departed[y]]] = True
            keys = np.flatnonzero(a & d)
            # Zero is isolated because P(w)=0 iff Q(w)=0. If a walk
            # must end at zero, it must have stayed there throughout.
            if not a[1:].any() or not d[1:].any():
                candidate = (0, np.array([0]))
                break
            if (2*t <= exponent and len(keys) <= limit
                    and (candidate is None or len(keys) < len(candidate[1]))):
                candidate = (t, keys)
            if (np.array_equal(arrived, a) and np.array_equal(departed, d)
                    or (t == 1 and len(keys) > 4096)):
                break
            arrived, departed = a, d
        if candidate is None:
            return None
        pad, keys = candidate
        # Gather only the small submatrix. The transpose has the same cut.
        loc = np.full(n, -1, dtype=np.int32)
        loc[keys] = np.arange(len(keys))
        i, j = loc[x], loc[y]
        keep = (i >= 0) & (j >= 0)
        core = np.zeros((len(keys), len(keys)), dtype=object)
        core[i[keep], j[keep]] = self._values[keep].astype(object)
        return pad, keys, core.T if self._transposed else core

    def extend(self, keys, steps):
        """Return sparse rows B**steps[keys,:], or skip if they grow too large."""
        if self.nnz > 65536:
            return None
        edges = {}
        for code, weight in zip(self._ids.tolist(), self._values.tolist()):
            x, y = divmod(code, self.left.bins)
            if self._transposed:
                x, y = y, x
            edges.setdefault(x, []).append((y, weight))
        rows = {(i, x): 1 for i, x in enumerate(keys.tolist())}
        for _ in range(steps):
            update = {}
            for (i, x), value in rows.items():
                for y, weight in edges.get(x, ()):
                    update[i, y] = update.get((i, y), 0) + value * weight
                if len(update) > 65536:
                    return None
            if self.modulus is not None:
                rows = {k: v % self.modulus for k, v in update.items() if v % self.modulus}
            else:
                rows = update
        pairs = np.array(list(rows), dtype=np.int32).reshape(-1, 2)
        return pairs[:, 0], pairs[:, 1], np.array(list(rows.values()), dtype=object)

    def apply(self, v, transpose=False):
        """Apply to one vector of bin sums, using bounded-size scatter batches."""
        n = self.left.bins
        v = vector(v, n, self.modulus)
        out = np.zeros(n, dtype=v.dtype)
        reverse = self._transposed != transpose
        batch = 65536
        with np.errstate(over="raise", invalid="raise"):
            for start in range(0, self.nnz, batch):
                part = slice(start, start + batch)
                row, col = np.divmod(self._ids[part], n)
                if reverse:
                    row, col = col, row
                np.add.at(out, row, self._values[part] * v[col])
        if self.modulus is not None:
            out %= self.modulus
        return out
