"""Infer the priority of digit comparisons in an ordered prefix kernel."""
from dataclasses import dataclass
from functools import cmp_to_key
from itertools import accumulate

import numpy as np


@dataclass(frozen=True)
class Digital:
    """Score by first different digit, numbering places from the least significant."""
    radix: int
    order: tuple
    scores: tuple
    kind = "digital"

    @property
    def shape(self):
        n = self.radix**len(self.order)
        return n, n

    @property
    def slots(self):
        return len(self.order) + len(self.scores) + 1

    @property
    def T(self):
        return self

    @property
    def coefficients(self):
        return (self.scores[0],) + tuple(y-x for x, y in zip(self.scores, self.scores[1:]))

    def __getitem__(self, ij):
        i, j = ij
        b = self.radix
        for k, p in enumerate(self.order):
            place = b**p
            if i // place % b != j // place % b:
                return self.scores[k]
        return self.scores[-1]

    def compose(self, other):
        if not isinstance(other, Digital) or (self.radix, self.order) != (other.radix, other.order):
            return NotImplemented
        left = right = 0
        count = 1
        coeff = []
        for a, b in zip(reversed(self.coefficients), reversed(other.coefficients)):
            left += count*a
            coeff.append(left*b + a*right)
            right += count*b
            count *= self.radix
        return Digital(self.radix, self.order, tuple(accumulate(reversed(coeff))))

    def __matmul__(self, v):
        b, order = self.radix, self.order
        axes = [len(order)-1-p for p in order]
        dims = (b,)*len(axes)
        x = np.asarray(v, dtype=object).reshape(dims).transpose(axes).ravel()
        levels = [x]
        while len(levels[-1]) > 1:
            levels.append(levels[-1].reshape(-1, b).sum(axis=1))
        out = np.zeros(1, dtype=object)
        for c, sums in zip(self.coefficients, reversed(levels)):
            if len(sums) > 1:
                out = np.repeat(out, b)
            out += c*sums
        return out.reshape(dims).transpose(np.argsort(axes)).ravel()


class _NotDigital(Exception):
    pass


def proposals(n, get):
    """A two-position difference reveals which digit wins."""
    if not get(0, 0) == get(n-1, n-1) == get(n//2, n//2):
        return
    for b in range(2, 10):
        m, q = 0, n
        while q > 1 and q % b == 0:
            q //= b
            m += 1
        if q != 1 or m < 2:
            continue
        steps = [b**j for j in range(m)]
        single = [get(0, x) for x in steps]
        if any(get(x, 0) != s or get(0, (b-1)*x) != s for x, s in zip(steps, single)):
            continue

        def compare(i, j):
            if single[i] == single[j]:
                return 0
            z = get(0, steps[i] + steps[j])
            if z == single[i]:
                return -1
            if z == single[j]:
                return 1
            raise _NotDigital

        positions = list(range(m))
        try:
            inferred = sorted(positions, key=cmp_to_key(compare))
        except _NotDigital:
            continue
        # Repeated scores can hide the priority order. Try natural orders too.
        for order in dict.fromkeys((tuple(inferred), tuple(positions), tuple(reversed(positions)))):
            scores = tuple(single[p] for p in order) + (get(0, 0),)
            yield Digital(b, order, scores)
