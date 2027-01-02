"""Exact eigenspaces of an ordered equal-arity prefix hierarchy."""
from dataclasses import dataclass
from fractions import Fraction
from operator import index

import numpy as np


def _exact(x):
    return Fraction(int(x.numerator),int(x.denominator)) if isinstance(x, Fraction) else index(x)


@dataclass(frozen=True)
class Levels:
    """The constant direction followed by one contrast space per level."""
    radix: int
    order: tuple
    spectrum: tuple
    status: str = "rule"
    kind = "contrasts"

    @classmethod
    def from_coefficients(cls, coefficients, *, radix=3, order=None, status="rule"):
        c = tuple(map(_exact, coefficients))
        b, m = index(radix), len(c)-1
        if m < 0 or b < 2:
            raise ValueError("need a nonempty profile and radix >= 2")
        order = tuple(reversed(range(m))) if order is None else tuple(map(index, order))
        if sorted(order) != list(range(m)):
            raise ValueError("invalid digit order")
        out = []
        s, size = 0, 1
        for a in reversed(c):
            s += size*a
            out.append(s)
            size *= b
        return cls(b, order, tuple(reversed(out)), status)

    @property
    def shape(self):
        n = self.radix**len(self.order)
        return n, n

    @property
    def slots(self):
        return len(self.spectrum) + len(self.order) + 1

    @property
    def multiplicities(self):
        b = self.radix
        return (1,) + tuple((b-1)*b**k for k in range(len(self.order)))

    @property
    def coefficients(self):
        m, b = len(self.order), self.radix
        return tuple(Fraction(x-y, b**(m-k)) for k,(x,y) in enumerate(
            zip(self.spectrum, self.spectrum[1:]+(0,))))

    @property
    def T(self):
        return self

    def __getitem__(self, ij):
        i,j = map(index,ij)
        n = self.shape[0]
        if not 0 <= i < n or not 0 <= j < n:
            raise IndexError("matrix index out of bounds")
        b = self.radix
        for k,p in enumerate(self.order):
            if i//b**p % b != j//b**p % b:
                return sum(self.coefficients[:k+1])
        return sum(self.coefficients)

    def __matmul__(self, other):
        if isinstance(other, Levels):
            if self.radix != other.radix or self.order != other.order:
                raise ValueError("incompatible contrast bases")
            values = tuple(x*y for x,y in zip(self.spectrum,other.spectrum))
            status = "sampled" if "sampled" in (self.status, other.status) else "derived"
            return Levels(self.radix,self.order,values,status)
        if len(other) != self.shape[0]:
            raise ValueError("wrong vector size")
        v = np.array([_exact(x) for x in other], dtype=object)
        if not self.order:
            return v*self.spectrum[0]
        b, m = self.radix, len(self.order)
        axes = [m-1-p for p in self.order]
        dims = (b,)*m
        nodes = [v.reshape(dims).transpose(axes).ravel()]
        while len(nodes[-1]) > 1:
            nodes.append(nodes[-1].reshape(-1,b).sum(axis=1))
        y = np.zeros(1, dtype=object)
        for a, sums in zip(self.coefficients, reversed(nodes)):
            if sums.size > 1:
                y = np.repeat(y,b)
            y += a*sums
        return y.reshape(dims).transpose(np.argsort(axes)).ravel()

    def __pow__(self, exponent):
        e = index(exponent)
        if e < 0 and 0 in self.spectrum:
            raise ValueError("singular hierarchy")
        values = tuple((Fraction(x) if e < 0 else x)**e for x in self.spectrum)
        return Levels(self.radix,self.order,values,self.status)
