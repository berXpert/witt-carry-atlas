"""Small executable models. Products use a closed rule or lazy successive actions."""
from dataclasses import dataclass
from operator import index

import numpy as np

from .kron import Kronecker
from .tree import Tree


@dataclass(frozen=True)
class Constant:
    n: int
    value: int
    kind = "constant"
    slots = 1

    @property
    def shape(self):
        return self.n, self.n

    @property
    def T(self):
        return self

    def __getitem__(self, ij):
        return self.value

    def __matmul__(self, v):
        return np.full(self.n, self.value*sum(v), dtype=object)

    def compose(self, other):
        if isinstance(other, Constant):
            return Constant(self.n, self.n*self.value*other.value)
        return NotImplemented


@dataclass(frozen=True)
class Chain:
    left: object
    right: object
    kind = "chain"

    @property
    def shape(self):
        return self.left.shape

    @property
    def slots(self):
        return self.left.slots + self.right.slots

    @property
    def T(self):
        return Chain(self.right.T, self.left.T)

    def __getitem__(self, ij):
        i, j = ij
        unit = np.zeros(self.shape[0], dtype=object)
        unit[j] = 1
        return (self @ unit)[i]

    def __matmul__(self, v):
        return self.left @ (self.right @ v)


@dataclass(frozen=True)
class Matrix:
    """An accepted model or product. The original data and oracle are not retained."""
    rule: object
    status: str

    @property
    def kind(self):
        return self.rule.kind

    @property
    def shape(self):
        return self.rule.shape

    @property
    def slots(self):
        return self.rule.slots

    @property
    def T(self):
        return Matrix(self.rule.T, self.status)

    def __repr__(self):
        return (f"Matrix({self.kind}, n={self.shape[0]}, slots={self.slots}, "
                f"status={self.status})")

    def __getitem__(self, ij):
        i, j = map(index, ij)
        n = self.shape[0]
        if not (0 <= i < n and 0 <= j < n):
            raise IndexError("matrix coordinate out of bounds")
        return self.rule[i,j]

    def apply_factors(self, vectors):
        if not isinstance(self.rule, Kronecker):
            raise TypeError("apply_factors requires a Kronecker model")
        return self.rule.apply_factors(vectors)

    def __matmul__(self, other):
        if isinstance(other, Matrix):
            if self.shape != other.shape:
                raise ValueError("matrix sizes differ")
            a, b = self.rule, other.rule
            product = NotImplemented
            if hasattr(a, "compose"):
                product = a.compose(b)
            elif isinstance(a, Kronecker) and isinstance(b, Kronecker) and a.radices == b.radices:
                product = a @ b
            elif isinstance(a, Tree) and isinstance(b, Tree):
                from .paired import product as pair_trees
                product = pair_trees(a,b)
            if product is NotImplemented:
                if self.shape[0] > 1_000_000:
                    raise ValueError("no compatible closed product and vector workspace is too large")
                product = Chain(a, b)
            exact = self.status == other.status == "exact"
            return Matrix(product, "exact" if exact else "sampled")
        if len(other) != self.shape[0]:
            raise ValueError("wrong vector length")
        return self.rule @ [index(x) for x in other]
