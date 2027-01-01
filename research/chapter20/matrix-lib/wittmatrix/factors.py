"""Bin-space factors. Every object implements apply, entry, and transpose."""
from dataclasses import dataclass

import numpy as np

from . import tree
from .axes import group, vector
from .bridge import Bridge
from .words import Words, _steps


def reduce_mod(x, modulus):
    return x if modulus is None else x % modulus


def multiply(x, y):
    if x.dtype.kind == "f" or y.dtype.kind == "f":
        return x.astype(float, copy=False) * y.astype(float, copy=False)
    return x * y


@dataclass(frozen=True)
class Profile:
    coeff: tuple

    def apply(self, v):
        return tree.apply(v, self.coeff)

    def entry(self, i, j):
        total = 0
        for weight in reversed(self.coeff):
            if i == j:
                total += weight
            i, j = i // 3, j // 3
        return total

    @property
    def T(self):
        return self


@dataclass(frozen=True)
class Diagonal:
    mass: np.ndarray

    def apply(self, v):
        return multiply(self.mass, v)

    def entry(self, i, j):
        return self.mass.item(i) if i == j else 0

    @property
    def T(self):
        return self


@dataclass(frozen=True)
class Scatter:
    """Joint action for two explicit labelings of the same objects."""
    left: np.ndarray
    right: np.ndarray
    size: int
    weights: object = None

    def apply(self, v):
        values = v[self.right]
        if self.weights is not None:
            values = multiply(self.weights, values)
        result = np.zeros(self.size, dtype=values.dtype)
        np.add.at(result, self.left, values)
        return result

    def entry(self, i, j):
        keep = (self.left == i) & (self.right == j)
        if self.weights is None:
            return int(keep.sum())
        return self.weights[keep].sum()

    @property
    def T(self):
        return Scatter(self.right, self.left, self.size, self.weights)


@dataclass(frozen=True)
class SmallCore:
    """Embed a small matrix at selected bin indices, summing repetitions."""
    left: np.ndarray
    right: np.ndarray
    size: int
    core: np.ndarray

    def apply(self, v):
        real = self.core.dtype.kind == "f" or v.dtype.kind == "f"
        dtype = float if real else object
        reduced = self.core.astype(dtype, copy=False) @ v[self.right].astype(dtype, copy=False)
        out = np.zeros(self.size, dtype=dtype)
        np.add.at(out, self.left, reduced)
        return out

    def entry(self, i, j):
        return self.core[np.ix_(self.left == i, self.right == j)].sum()

    @property
    def T(self):
        return SmallCore(self.right, self.left, self.size, self.core.T)


@dataclass(frozen=True)
class WalkCore:
    """L.T @ core @ R with sparse rectangular L and R stored as triples."""
    left: tuple
    right: tuple
    size: int
    core: np.ndarray

    def apply(self, v):
        i, x, a = self.right
        j, y, b = self.left
        dtype = float if v.dtype.kind == "f" else object
        sums = np.zeros(len(self.core), dtype=dtype)
        np.add.at(sums, i, multiply(a, v[x]))
        values = self.core.astype(dtype, copy=False) @ sums
        out = np.zeros(self.size, dtype=dtype)
        np.add.at(out, y, multiply(b, values[j]))
        return out

    def entry(self, x, y):
        i, p, a = self.left
        j, q, b = self.right
        l, r = p == x, q == y
        return a[l] @ self.core[np.ix_(i[l], j[r])] @ b[r]

    @property
    def T(self):
        return WalkCore(self.right, self.left, self.size, self.core.T)


@dataclass(frozen=True)
class PairAction:
    """For small depths, evolve pairs of keys instead of enumerating long words."""
    left: Words
    right: Words
    modulus: object

    def apply(self, v):
        n = self.left.bins
        state = np.zeros((n, n), dtype=v.dtype)
        state[0] = v
        # A transpose sums over inverse words, which reverse letter order.
        maps = _steps(self.left.depth)[self.left.side == "prefix"]
        for _ in range(self.left.length):
            update = np.zeros_like(state)
            for g in maps:
                update += state[np.ix_(g, g)]
            state = reduce_mod(update, self.modulus)
        return state[:, 0].copy()

    def entry(self, i, j):
        v = np.zeros(self.left.bins, dtype=object)
        v[j] = 1
        return self.apply(v)[i]

    @property
    def T(self):
        return PairAction(self.right, self.left, self.modulus)


def join(left, right, modulus, weights=None, factors=None, masses=None):
    if left.size != right.size or left.depth != right.depth:
        raise ValueError("middle axes must have equal sizes and depths")
    if sum(x is not None for x in (weights, factors, masses)) > 1:
        raise ValueError("choose only one middle weighting")
    if left == right:
        if factors is not None:
            if not isinstance(left, Words):
                raise TypeError("factored weights require a Words axis")
            mass = left.weighted(factors)
        elif weights is not None:
            mass = group(left, weights, modulus)
        elif masses is not None:
            mass = vector(masses, left.bins, modulus)
        else:
            mass = left.counts()
        return Diagonal(reduce_mod(mass, modulus))
    if factors is not None or masses is not None:
        raise ValueError("aggregated weights require an identical middle key map")
    if weights is None and isinstance(left, Words) and isinstance(right, Words):
        try:
            return Bridge(left, right, modulus)
        except ValueError:
            if left.depth > 5:
                raise
            return PairAction(left, right, modulus)
    w = None if weights is None else vector(weights, left.size, modulus)
    return Scatter(left.keys(), right.keys(), left.bins, w)


def simplify(steps, modulus):
    out = []
    with np.errstate(over="raise", invalid="raise"):
        for step in steps:
            if out and isinstance(out[-1], Diagonal) and isinstance(step, Diagonal):
                step = Diagonal(reduce_mod(multiply(out.pop().mass, step.mass), modulus))
            out.append(step)
    return tuple(out)


def action(steps, v, modulus):
    with np.errstate(over="raise", invalid="raise"):
        for step in reversed(steps):
            v = reduce_mod(step.apply(v), modulus)
        if v.dtype.kind == "f" and not np.isfinite(v).all():
            raise OverflowError("nonfinite output")
        return v


def binary_power(base, exponent, modulus):
    # The modular entries are already reduced. Bound a complete inner
    # product before using the fixed-width integer kernel.
    if modulus and len(base) * (modulus-1)**2 < 2**63:
        base = base.astype(np.int64)
    result = np.eye(len(base), dtype=base.dtype)
    with np.errstate(over="raise", invalid="raise"):
        while exponent:
            if exponent & 1:
                result = reduce_mod(result @ base, modulus)
            exponent //= 2
            if exponent:
                base = reduce_mod(base @ base, modulus)
    return result.astype(object) if result.dtype.kind == "i" else result
