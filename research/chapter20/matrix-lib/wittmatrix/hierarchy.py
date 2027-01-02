"""Exact algebra for kernels on all ternary keys, once each in numeric order."""
from dataclasses import dataclass
from fractions import Fraction
from typing import Optional

import numpy as np

from .axes import integer


def _scalar(value, modulus):
    if modulus is None and isinstance(value, Fraction):
        # Fraction itself can contain fixed-width NumPy scalars.
        n, d = int(value.numerator), int(value.denominator)
        return n if d == 1 else Fraction(n, d)
    value = integer(value, "value")
    return value if modulus is None else value % modulus


@dataclass(frozen=True, init=False)
class Hierarchy:
    """Sum of prefix equality matrices E_i on all m-trit keys.

    Give m+1 coefficients from the root (all ones) to the leaves (identity).
    Products and inverses use O(m) scalar operations. Applying to an explicit
    vector also reads and writes all 3**m entries of that vector.
    """

    coefficients: tuple
    modulus: Optional[int]

    def __init__(self, coefficients, *, modulus=None):
        if modulus is not None:
            modulus = integer(modulus, "modulus")
            if modulus < 2:
                raise ValueError("modulus must be at least 2")
        values = tuple(_scalar(c, modulus) for c in coefficients)
        if not values:
            raise ValueError("at least a root coefficient is required")
        object.__setattr__(self, "coefficients", values)
        object.__setattr__(self, "modulus", modulus)

    @property
    def depth(self):
        return len(self.coefficients) - 1

    @property
    def shape(self):
        n = 3**self.depth
        return n, n

    @property
    def T(self):
        return self

    def _reduce(self, x):
        return x if self.modulus is None else x % self.modulus

    def __getitem__(self, pair):
        i, j = pair
        i, j = integer(i, "row"), integer(j, "column")
        n = self.shape[0]
        if not (0 <= i < n and 0 <= j < n):
            raise IndexError("key outside hierarchy")
        k = self.depth
        while i != j:
            i, j = i // 3, j // 3
            k -= 1
        return self._reduce(sum(self.coefficients[:k+1]))

    def trace(self):
        return self._reduce(self.shape[0] * sum(self.coefficients))

    def __matmul__(self, other):
        if not isinstance(other, Hierarchy):
            return self._apply(other)
        if self.depth != other.depth or self.modulus != other.modulus:
            raise ValueError("hierarchies require matching depth and modulus")
        # E_i E_j = 3**(m-max(i,j)) E_min(i,j).
        # Accumulate suffix sums, with equal-depth terms on the left.
        alpha = beta = 0
        width = 1
        result = []
        for a, b in zip(reversed(self.coefficients), reversed(other.coefficients)):
            alpha = self._reduce(alpha + width*a)
            result.append(self._reduce(alpha*b + a*beta))
            beta = self._reduce(beta + width*b)
            width = self._reduce(3*width)
        return Hierarchy(reversed(result), modulus=self.modulus)

    def inverse(self):
        """Rational inverse, or modular inverse when every suffix sum is a unit."""
        width, alpha, beta = 1, 0, 0
        result = []
        for j, a in enumerate(reversed(self.coefficients)):
            alpha = self._reduce(alpha + width*a)
            # Solve the product recurrence against the identity profile.
            rhs = int(j == 0) - a*beta
            if self.modulus is None:
                if not alpha:
                    raise ValueError("singular hierarchy")
                b = Fraction(rhs, alpha)
            else:
                try:
                    b = rhs * pow(alpha, -1, self.modulus) % self.modulus
                except ValueError as error:
                    raise ValueError("hierarchy is not invertible modulo this modulus") from error
            result.append(b)
            beta = self._reduce(beta + width*b)
            width = self._reduce(3*width)
        return Hierarchy(reversed(result), modulus=self.modulus)

    def __pow__(self, exponent):
        exponent = integer(exponent, "exponent")
        factor = self.inverse() if exponent < 0 else self
        exponent = abs(exponent)
        scalar = 1
        if self.modulus is not None and exponent >= self.modulus:
            unit = self.modulus
            while unit % 3 == 0:
                unit //= 3
            if unit == 1:
                # Write H = aI + R. R**k has a factor 3**(k-1), so every
                # term containing R in H**(3**h) vanishes modulo 3**h.
                rest = exponent % self.modulus
                scalar = pow(factor.coefficients[-1], exponent-rest, self.modulus)
                exponent = rest
        result = Hierarchy((0,)*self.depth + (scalar,), modulus=self.modulus)
        while exponent:
            if exponent % 2:
                result = result @ factor
            exponent //= 2
            if exponent:
                factor = factor @ factor
        return result

    def _apply(self, vector):
        data = np.asarray(vector, dtype=object)
        if data.shape != (self.shape[0],):
            raise ValueError(f"expected a vector of length {self.shape[0]}")
        leaf = np.fromiter((_scalar(v, self.modulus) for v in data), dtype=object)
        levels = [leaf]
        while levels[-1].size > 1:
            levels.append(self._reduce(levels[-1].reshape(-1, 3).sum(axis=1)))
        out = self._reduce(levels[-1] * self.coefficients[0])
        for a, sums in zip(self.coefficients[1:], reversed(levels[:-1])):
            out = self._reduce(np.repeat(out, 3) + sums*a)
        return out
