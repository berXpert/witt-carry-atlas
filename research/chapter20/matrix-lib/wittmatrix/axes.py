"""Explicit grouping and the numeric boundary between exact and floating arithmetic."""
from numbers import Integral
from operator import index

import numpy as np


def integer(x, name):
    if isinstance(x, bool) or not isinstance(x, Integral):
        raise TypeError(f"{name} must be an integer")
    return index(x)


def scalar(x, modulus=None):
    if isinstance(x, Integral):
        return int(x) if modulus is None else int(x) % modulus
    if not isinstance(x, (float, np.floating)) or modulus is not None:
        raise TypeError("use real numbers, or integers only with a modulus")
    if not np.isfinite(float(x)):
        raise ValueError("nonfinite number")
    return float(x)


def vector(values, size, modulus=None):
    """Copy to Python integers or double precision. Avoid inferring a float from big ints."""
    if not isinstance(values, np.ndarray):
        values = np.asarray(values, dtype=object)
    if values.shape != (size,):
        raise ValueError(f"expected a vector of length {size}")
    if values.dtype.kind in "iu":
        out = values.astype(object)
    elif values.dtype.kind == "f" and modulus is None:
        out = values.astype(np.float64)
        if not np.isfinite(out).all():
            raise ValueError("nonfinite number")
    elif values.dtype.kind == "O":
        vals = [scalar(x, modulus) for x in values]
        out = np.array(vals, dtype=float if any(isinstance(x, float) for x in vals) else object)
    else:
        raise TypeError("use numeric vectors, integers only with a modulus")
    return out if modulus is None else out % modulus


def group(axis, values, modulus):
    """Accumulate fixed-width inputs directly only when all partial sums fit."""
    if (isinstance(values, np.ndarray) and values.dtype.kind in "iu"
            and values.shape == (axis.size,)):
        bound = max(abs(int(values.min())), abs(int(values.max())))
        if bound * axis.size < 2**63:
            out = np.zeros(axis.bins, dtype=np.int64)
            np.add.at(out, axis.keys(), values.astype(np.int64, copy=False))
            out = out.astype(object)
            return out if modulus is None else out % modulus
    vals = vector(values, axis.size, modulus)
    out = np.zeros(axis.bins, dtype=vals.dtype)
    with np.errstate(over="raise", invalid="raise"):
        np.add.at(out, axis.keys(), vals)
    return out if modulus is None else out % modulus


class Groups:
    """A caller-supplied ternary key for each item. Reuse an instance for aligned products."""

    def __init__(self, keys, depth):
        self._depth = integer(depth, "depth")
        if not 1 <= self.depth <= 12:
            raise ValueError("depth must be 1..12")
        ids = np.asarray(keys)
        if ids.ndim != 1 or not ids.size or ids.dtype.kind not in "iu":
            raise ValueError("expected a nonempty 1-D integer sequence of keys")
        if ids.min() < 0 or ids.max() >= self.bins:
            raise ValueError(f"keys must be in [0, {self.bins})")
        self._ids = ids.astype(np.int32)
        self._ids.flags.writeable = False
        self._counts = np.bincount(self._ids, minlength=self.bins).astype(object)
        self._counts.flags.writeable = False

    @property
    def depth(self):
        return self._depth

    @property
    def bins(self):
        return 3**self.depth

    @property
    def size(self):
        return len(self._ids)

    def key(self, i):
        i = integer(i, "position")
        if not 0 <= i < self.size:
            raise IndexError("position outside axis")
        return int(self._ids[i])

    def keys(self):
        return self._ids.view()

    def counts(self):
        return self._counts.view()

    def __repr__(self):
        return f"Groups(size={self.size}, depth={self.depth})"
