"""Factorized operators U_left F U_right.T with one nonzero per row of U."""
from dataclasses import dataclass
from functools import cached_property

import numpy as np

from . import tree
from .axes import Groups, group, integer, scalar, vector
from .bridge import Bridge
from .factors import (Diagonal, Profile, SmallCore, WalkCore, action, binary_power,
                      join, reduce_mod, simplify)
from .words import Words


@dataclass(frozen=True, eq=False)
class Result:
    """One value per row key. Index the result without listing the rows."""
    axis: object
    values: np.ndarray
    modulus: object = None

    def __post_init__(self):
        if not isinstance(self.axis, (Groups, Words)):
            raise TypeError("expected a Words or Groups axis")
        if self.modulus is not None:
            modulus = integer(self.modulus, "modulus")
            if modulus < 2:
                raise ValueError("modulus must be at least 2")
            object.__setattr__(self, "modulus", modulus)
        values = vector(self.values, self.axis.bins, self.modulus)
        values.flags.writeable = False
        object.__setattr__(self, "values", values.view())

    def __getitem__(self, i):
        return self.values.item(self.axis.key(i))

    def expand(self):
        return self.values[self.axis.keys()]

    def total(self):
        total = self.axis.counts() @ self.values
        return scalar(total, self.modulus)


@dataclass(frozen=True, eq=False, init=False)
class Matrix:
    """Prefix similarity operator. Omit coefficients to test exact key equality."""

    rows: object
    cols: object
    modulus: object
    _steps: tuple
    _copies: int

    def __init__(self, rows, cols, coefficients=None, *, modulus=None):
        if not all(isinstance(a, (Words, Groups)) for a in (rows, cols)):
            raise TypeError("each axis must be Words or Groups")
        if rows.depth != cols.depth:
            raise ValueError("axes must have equal depth")
        if modulus is not None:
            modulus = integer(modulus, "modulus")
            if modulus < 2:
                raise ValueError("modulus must be at least 2")
        steps = ()
        if coefficients is not None:
            c = tuple(scalar(x, modulus) for x in coefficients)
            if len(c) != rows.depth + 1:
                raise ValueError("include one coefficient per depth, starting at 0")
            if c != (0,) * rows.depth + (1,):
                steps = (Profile(c),)
        pure = (not steps and isinstance(rows, Words) and isinstance(cols, Words)
                and rows.length == cols.length and rows.side != cols.side)
        self._init(rows, cols, modulus, steps, int(pure))

    def _init(self, rows, cols, modulus, steps, copies):
        object.__setattr__(self, "rows", rows)
        object.__setattr__(self, "cols", cols)
        object.__setattr__(self, "modulus", modulus)
        object.__setattr__(self, "_steps", steps)
        object.__setattr__(self, "_copies", copies)

    def _new(self, rows, cols, steps, copies=0):
        result = object.__new__(Matrix)
        result._init(rows, cols, self.modulus, simplify(steps, self.modulus), copies)
        return result

    @classmethod
    def cancellation(cls, length, depth=9, *, modulus=None):
        """Square Chapter 20 cancellation operator in the original word order."""
        return cls(Words(length, depth), Words(length, depth, "suffix"), modulus=modulus)

    @property
    def shape(self):
        return self.rows.size, self.cols.size

    @property
    def T(self):
        return self._new(self.cols, self.rows, (s.T for s in reversed(self._steps)), self._copies)

    def __repr__(self):
        return f"Matrix(shape={self.shape}, bins={self.rows.bins}, modulus={self.modulus})"

    def plan(self):
        """The order of operations, listed as factors from left to right."""
        parts = []
        for step in self._steps:
            label = type(step).__name__
            if isinstance(step, Bridge):
                label += f"(length={step.residual_length}, nnz={step.nnz})"
            if isinstance(step, (SmallCore, WalkCore)):
                label += f"({len(step.core)})"
            parts.append(label)
        return tuple(parts) or ("Equality",)

    def compose(self, other, *, weights=None, factors=None, masses=None):
        """Return self @ diag(w) @ other. Exactly one weighting is optional."""
        if not isinstance(other, Matrix):
            raise TypeError("compose expects another Matrix")
        if self.modulus != other.modulus:
            raise ValueError("moduli must match")
        copies = 0
        if (self._copies and other._copies and self.rows == other.rows and self.cols == other.cols
                and weights is None and factors is None and masses is None):
            copies = self._copies + other._copies
            if copies > 2:
                return Matrix(self.rows, self.cols, modulus=self.modulus) ** copies
        link = join(self.cols, other.rows, self.modulus, weights, factors, masses)
        return self._new(self.rows, other.cols, self._steps + (link,) + other._steps, copies)

    def __matmul__(self, rhs):
        if isinstance(rhs, Matrix):
            return self.compose(rhs)
        if isinstance(rhs, Inverse):
            return (rhs @ self.T).T
        if isinstance(rhs, Result):
            if rhs.modulus != self.modulus:
                raise ValueError("moduli must match")
            link = join(self.cols, rhs.axis, self.modulus)
            return self._run(action((link,), rhs.values, self.modulus))
        return self.matvec(rhs)

    def _run(self, values):
        out = action(self._steps, values, self.modulus)
        return Result(self.rows, out, self.modulus)

    def apply_bins(self, sums):
        """Consume column sums per key, returning a compact row Result."""
        return self._run(vector(sums, self.cols.bins, self.modulus))

    def apply_factors(self, factors):
        """Consume product-form weights, one 4-tuple per column letter."""
        if not isinstance(self.cols, Words):
            raise TypeError("factored inputs require a Words column axis")
        return self._run(reduce_mod(self.cols.weighted(factors), self.modulus))

    def matvec(self, v, *, compact=False):
        """Apply to a vector supplied explicitly. Set compact=True for keyed output."""
        result = self._run(group(self.cols, v, self.modulus))
        return result if compact else result.expand()

    @cached_property
    def _index(self):
        # Build only on first point lookup, never on a matvec.
        if len(self._steps) == 3:
            a, d, b = self._steps
            if isinstance(a, Profile) and isinstance(b, Profile) and isinstance(d, Diagonal):
                return tree.ProductIndex(d.mass, a.coeff, b.coeff)
        return None

    def _entry(self, i, j):
        if not self._steps:
            return int(i == j)
        if len(self._steps) == 1:
            value = self._steps[0].entry(i, j)
        elif self._index is not None:
            value = self._index.entry(i, j)
        else:
            impulse = np.zeros(self.cols.bins, dtype=object)
            impulse[j] = 1
            value = action(self._steps, impulse, self.modulus).item(i)
        return scalar(value, self.modulus)

    def __getitem__(self, ij):
        i, j = ij
        return self._entry(self.rows.key(i), self.cols.key(j))

    def to_dense(self, *, limit=1_000_000):
        """Small references only. Guard before obtaining either list of keys."""
        if self.rows.size * self.cols.size > limit:
            raise ValueError("dense limit exceeded; use A[i,j] or A @ v")
        left, right = self.rows.keys(), self.cols.keys()
        if not self._steps:
            return (left[:, None] == right).astype(object)
        columns, inverse = np.unique(right, return_inverse=True)
        values = []
        unit = np.zeros(self.cols.bins, dtype=object)
        for j in columns:
            unit[j] = 1
            values.append(action(self._steps, unit, self.modulus)[left])
            unit[j] = 0
        return np.stack(values, axis=1)[:, inverse]

    def inverse(self, *, shift):
        """Lazy real inverse of shift*I + self for a positive same-axis kernel."""
        return Inverse(self, shift)

    def solve(self, rhs, *, shift):
        return self.inverse(shift=shift) @ rhs

    def __pow__(self, exponent):
        """Compute positive powers with shortcuts for small residual operators."""
        e = integer(exponent, "exponent")
        if self.rows.size != self.cols.size or e < 1:
            raise ValueError("powers require a square matrix and a positive exponent")
        if e == 1:
            return self
        if self._copies > 1:
            base = Matrix(self.rows, self.cols, modulus=self.modulus)
            return base ** (self._copies * e)
        if e == 2:
            return self @ self
        result = self._power(e)
        if self._copies:
            object.__setattr__(result, "_copies", e)
        return result

    def _power(self, e):
        mod = self.modulus
        if mod is None and e > 10000:
            raise ValueError("unbounded growth: use modular arithmetic for very high powers")
        n = self.rows.bins
        if mod is None and self.rows == self.cols and (
                not self._steps or len(self._steps) == 1 and isinstance(self._steps[0], Diagonal)):
            # Bound integer payload before requesting a potentially large population.
            bits = (e-1) * self.cols.size.bit_length()
            if self._steps and self._steps[0].mass.dtype.kind == "O":
                bits += e * max(abs(int(x)).bit_length() for x in self._steps[0].mass)
            if n * bits > 512 * 2**20 * 8:
                raise ValueError("power may exceed 512 MiB in integer digits; use a modulus")
        link = join(self.cols, self.rows, mod)
        if isinstance(link, Diagonal) and (not self._steps or
                (len(self._steps) == 1 and isinstance(self._steps[0], Diagonal))):
            # (d J_s)^e = d (s d)^(e-1) J_s on every equality block.
            vals = self._steps[0].mass if self._steps else np.ones(n, dtype=object)
            def power(d, s):
                value = d * pow(s*d, e-1, mod) if mod else d * pow(s*d, e-1)
                return scalar(value, mod)
            data = [power(d, s) for d, s in zip(vals.tolist(), link.mass.tolist())]
            return self._new(self.rows, self.cols, (Diagonal(vector(data, n, mod)),))

        if isinstance(link, Bridge) and not self._steps:
            cut = link.power_core(e-1)
            if cut is not None:
                pad, keys, core = cut
                raised = binary_power(core, e-1-2*pad, mod)
                if pad:
                    left = link.T.extend(keys, pad)
                    right = link.extend(keys, pad)
                    if left is not None and right is not None:
                        return self._new(self.rows, self.cols, (WalkCore(left, right, n, raised),))
                small = SmallCore(keys, keys, n, raised)
                ends = (link,) * pad
                return self._new(self.rows, self.cols, ends + (small,) + ends)
        if isinstance(link, Bridge) and link.residual_length <= 3:
            # F E_left (E_right.T F E_left)^(e-2) E_right.T F.
            r = link.residual_length
            i = Words(r, self.cols.depth, self.cols.side).keys()
            j = Words(r, self.rows.depth, self.rows.side).keys()
            small = self._restrict(self._steps, j, i)
            power = SmallCore(i, j, n, binary_power(small, e-2, mod))
            return self._new(self.rows, self.cols, self._steps + (power,) + self._steps)
        if n <= 81:
            keys = np.arange(n)
            small = self._restrict((link,) + self._steps, keys, keys)
            power = SmallCore(keys, keys, n, binary_power(small, e-1, mod))
            return self._new(self.rows, self.cols, self._steps + (power,))
        if (len(self._steps) + 1) * e > 512:
            raise ValueError("power would need too many factors; no small core found")
        return self._new(self.rows, self.cols,
                         self._steps + ((link,) + self._steps) * (e-1))

    def _restrict(self, factors, rows, cols):
        columns = []
        v = np.zeros(self.cols.bins, dtype=object)
        for j in cols:
            v[j] = 1
            columns.append(action(factors, v, self.modulus)[rows])
            v[j] = 0
        return np.stack(columns, axis=1)


@dataclass(frozen=True, eq=False)
class _Solve:
    """R=(shift I + H D)^-1 on bin values, D is diagonal population."""
    counts: np.ndarray
    coeff: tuple
    shift: float
    transpose: bool = False

    @property
    def T(self):
        return _Solve(self.counts, self.coeff, self.shift, not self.transpose)

    def apply(self, v):
        # On occupied bins R.T = D R D^-1. Empty bins are annihilated
        # by U, so neither action needs an inverse count there.
        counts = self.counts.astype(float)
        values = v.astype(float)
        rhs = np.where(counts > 0, values, 0) if self.transpose else counts * values
        means = tree.solve_means(counts, rhs, self.coeff, self.shift)
        return counts * means if self.transpose else means

    def entry(self, i, j):
        v = np.zeros(len(self.counts))
        v[j] = 1
        return self.apply(v)[i]


class Inverse:
    """Action of an identity-shifted positive kernel's inverse, in float64."""

    def __init__(self, matrix, shift):
        if matrix.modulus is not None or matrix.rows != matrix.cols:
            raise ValueError("inverse requires a non-modular same-axis kernel")
        self.axis = matrix.rows
        self.shape = matrix.shape
        self.shift = float(scalar(shift))
        if not matrix._steps:
            self.coeff = (0,) * self.axis.depth + (1,)
        elif len(matrix._steps) == 1 and isinstance(matrix._steps[0], Profile):
            self.coeff = matrix._steps[0].coeff
        else:
            raise ValueError("inverse requires a single prefix kernel")
        if self.shift <= 0 or min(self.coeff) < 0:
            raise ValueError("require shift > 0 and nonnegative coefficients")

    @property
    def T(self):
        return self

    def _means(self, sums):
        return tree.solve_means(self.axis.counts(), sums, self.coeff, self.shift)

    def __matmul__(self, rhs):
        if isinstance(rhs, Matrix):
            if rhs.rows != self.axis or rhs.modulus is not None:
                raise ValueError("inverse composition requires a matching axis and real domain")
            step = _Solve(self.axis.counts(), self.coeff, self.shift)
            return rhs._new(rhs.rows, rhs.cols, (step,) + rhs._steps)
        if isinstance(rhs, Result):
            if rhs.axis != self.axis or rhs.modulus is not None:
                raise ValueError("compact result must use the inverse axis and real domain")
            step = _Solve(self.axis.counts(), self.coeff, self.shift)
            return Result(self.axis, step.apply(rhs.values))
        values = vector(rhs, self.axis.size).astype(float)
        keys = self.axis.keys()
        sums = group(self.axis, values, None)
        avg = sums[keys] / self.axis.counts().astype(float)[keys]
        return (values - avg) / self.shift + self._means(sums)[keys]

    def __getitem__(self, ij):
        i, j = ij
        x, y = self.axis.key(i), self.axis.key(j)
        def position(k):
            if isinstance(k, str):
                return int("".join(str("ABCD".index(c)) for c in k) or "0", 4)
            return int(k)
        unit = np.zeros(self.axis.bins)
        unit[y] = 1
        centered = float(position(i) == position(j)) - float(x == y) / self.axis.counts()[y]
        return centered / self.shift + self._means(unit)[x]
