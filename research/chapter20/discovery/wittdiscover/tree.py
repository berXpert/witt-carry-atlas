"""Adaptive proposals for hidden hierarchical similarities over integers."""
from dataclasses import dataclass
from operator import index

import numpy as np

MAX_ROWS = 1_000_000


@dataclass(frozen=True)
class Tree:
    """The score at the lowest shared ancestor, in the original record order.

    A node number exceeds its parent's number. Multiple records may share a
    leaf. Entries use O(height) time and a matvec takes O(records + nodes).
    """
    rows: tuple
    cols: tuple
    parent: tuple
    score: tuple

    @property
    def kind(self):
        return "tree" if self.rows is self.cols else "cross-tree"

    @property
    def slots(self):
        axes = len(self.rows) + (0 if self.rows is self.cols else len(self.cols))
        return axes + 2 * len(self.parent)

    @property
    def shape(self):
        return len(self.rows), len(self.cols)

    @property
    def T(self):
        if self.rows is self.cols:
            return self
        return Tree(self.cols, self.rows, self.parent, self.score)

    def __getitem__(self, pair):
        i, j = map(index, pair)
        if not (0 <= i < len(self.rows) and 0 <= j < len(self.cols)):
            raise IndexError("record outside the tree")
        x, y = self.rows[i], self.cols[j]
        while x != y:
            # Only the larger index is guaranteed not to be an ancestor.
            if x > y:
                x = self.parent[x]
            else:
                y = self.parent[y]
        return self.score[x]

    def __matmul__(self, rhs):
        if not isinstance(rhs, (tuple, list, np.ndarray)):
            return NotImplemented
        v = np.asarray(rhs, dtype=object)
        if v.shape != (len(self.cols),):
            raise ValueError("expected one integer per column")
        # First sum weights upward, then accumulate each node's increment
        # times the mass below it on the path from the root.
        sums = [0] * len(self.parent)
        for node, value in zip(self.cols, v):
            sums[node] += index(value)
        for node in range(len(sums) - 1, 0, -1):
            sums[self.parent[node]] += sums[node]
        sums[0] *= self.score[0]
        for node in range(1, len(sums)):
            p = self.parent[node]
            sums[node] = sums[p] + (self.score[node] - self.score[p]) * sums[node]
        return np.array([sums[x] for x in self.rows], dtype=object)


def fit(n, get):
    """Propose a monotone tree with one common diagonal score.

    A pivot row reveals the levels on that record's path. All records meeting
    it at one level form a bucket. Two different buckets meet at the shallower
    level. A bucket may contain several siblings so recursion can return a
    node at its parent's level. Equal edges are contracted.

    Outside this model class, sampled rows do not certify unseen entries.
    The caller must validate the proposal. Oracle exceptions propagate.
    """
    n = index(n)
    if n < 1 or n > MAX_ROWS:
        return None

    # Reject common failures before allocating an array of record labels.
    pilot = sorted({0, n // 3, (2 * n) // 3, n - 1})
    sample = {(i, j): index(get(i, j)) for i in pilot for j in pilot}
    diagonal = sample[0, 0]
    sign = 0
    for i in pilot:
        if sample[i, i] != diagonal:
            return None
        for j in pilot:
            x = sample[i, j]
            if x != sample[j, i]:
                return None
            if x != diagonal:
                direction = 1 if x < diagonal else -1
                if sign and sign != direction:
                    return None
                sign = direction
    for i in pilot:
        for j in pilot:
            for k in pilot:
                if sign * sample[i, j] < min(sign * sample[i, k], sign * sample[k, j]):
                    return None
    for i in range(n):
        if i not in pilot and index(get(i, i)) != diagonal:
            return None
    return _recover(n, get, diagonal, sign, sample)


def _recover(n, get, diagonal=None, sign=1, sample=None):
    """Same-axis search uses a known diagonal. Cross-axis search infers it."""
    cross = diagonal is None
    # Cap total work even for a star or a succession of highly skewed cuts.
    passes = max(1, 2 * (n - 1).bit_length())
    budget = (2 if cross else 1) * n * passes
    records = list(range(n))
    todo = [(records, records, -1)]
    left = [-1] * n
    right = [-1] * n if cross else left
    parent, score = [], []

    while todo:
        rows, cols, node = todo.pop()
        budget -= len(cols) + (len(rows) - 1 if cross else -1)
        if budget < 0:
            return None
        pivot = rows[0]
        if cross:
            # A column attaining the leaf score is the pivot's mate.
            cb = {}
            for j in cols:
                x = index(get(pivot, j))
                cb.setdefault(x, []).append(j)
            if diagonal is None:
                diagonal = max(cb)
            if max(cb) != diagonal:
                return None
            mate = cb[diagonal][0]
            rb = {diagonal: [pivot]}
            for i in rows[1:]:
                x = index(get(i, mate))
                rb.setdefault(x, []).append(i)
            if rb.keys() != cb.keys():
                return None
        else:
            rb = cb = {diagonal: [pivot]}
            for j in cols[1:]:
                x = sample.get((pivot, j))
                if x is None:
                    x = index(get(pivot, j))
                cb.setdefault(x, []).append(j)
            if not sign and len(cb) > 1:
                sign = 1 if min(cb) < diagonal else -1

        # Process the pivot path from the root toward the leaf.
        for x in sorted(cb, reverse=(sign < 0)):
            if x == diagonal:
                continue
            if sign * (diagonal - x) < 0 or (node >= 0 and sign * (x - score[node]) < 0):
                return None
            if node < 0 or score[node] != x:
                parent.append(node)
                score.append(x)
                node = len(parent) - 1
            todo.append((rb[x], cb[x], node))
        parent.append(node)
        score.append(diagonal)
        for i in rb[diagonal]:
            left[i] = len(parent) - 1
        if cross:
            for j in cb[diagonal]:
                right[j] = len(parent) - 1

    labels = tuple(left)
    return Tree(labels, tuple(right) if cross else labels, tuple(parent), tuple(score))
