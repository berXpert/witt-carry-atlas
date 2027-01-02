"""A small exact cross approximation fallback, without a floating rank tolerance."""
from dataclasses import dataclass
from fractions import Fraction

import numpy as np


def _simplify(x):
    return x.numerator if x.denominator == 1 else x


@dataclass(frozen=True)
class LowRank:
    left: tuple
    right: tuple
    kind = "low-rank"

    @property
    def shape(self):
        n = len(self.left[0])
        return n, n

    @property
    def slots(self):
        return 2 * len(self.left) * self.shape[0]

    @property
    def T(self):
        return LowRank(self.right, self.left)

    def __getitem__(self, ij):
        i, j = ij
        return _simplify(sum(u[i]*v[j] for u,v in zip(self.left, self.right)))

    def __matmul__(self, x):
        y = [0]*len(x)
        for u,v in zip(self.left, self.right):
            t = sum(a*b for a,b in zip(x, v))
            y = [old + a*t for old,a in zip(y,u)]
        return np.array([_simplify(a) for a in y], dtype=object)


def fit(n, get, pairs, max_rank=4):
    """Pivot on known errors. Stop after max_rank independent corrections."""
    left, right = [], []

    def residual(i, j):
        return get(i,j) - sum(a[i]*b[j] for a,b in zip(left, right))

    for _ in range(max_rank):
        p = next(((i,j) for i,j in pairs if residual(i,j)), None)
        if p is None:
            break
        i,j = p
        pivot = residual(i,j)
        u = tuple(_simplify(residual(k,j)) for k in range(n))
        v = tuple(_simplify(Fraction(residual(i,k), pivot)) for k in range(n))
        left.append(u)
        right.append(v)
    return LowRank(tuple(left), tuple(right)) if left else None
