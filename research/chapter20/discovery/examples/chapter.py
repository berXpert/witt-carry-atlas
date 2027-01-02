"""Chapter 20 controls for blind discovery.

partner returns the integer pass matrix in notes/Witt-product-memory.md
or its ordinary row Gram matrix. At 81 the ordinary data are the archived
minimum-width-four product test. Modular tables use exactly 4, 5 or 6 trits
and are regenerated from the ghost recurrence in replay/census.cpp.

slopes uses the sign-pair action of notes/Witt-tensor.md sections 1 and 4.
It supplies an entry oracle and an independent reference action. Discovery
receives no keys, digit widths or operators from these controls.
"""
from functools import lru_cache
from operator import index
from pathlib import Path

import numpy as np


DATA = Path(__file__).resolve().parents[2] / "data"


def _orders(width, place, terms):
    """Order before and after appending 1, at the local coordinate t=place+u.

    Work modulo 3**(top+1) and u**terms. A nonzero coefficient in this
    truncation determines the exact local order. The largest intermediate
    convolution coefficient is bounded by 256 * (3**9 - 1)**2 < 2**63.
    """
    top = width + 2
    modulus = 3**(top + 1)
    orders = np.empty((3**width, 2), dtype=np.int64)

    def cube(v, mod):
        square = np.convolve(v, v)[:terms] % mod
        return np.convolve(square, v)[:terms] % mod

    def divide(v, q):
        if np.any(v % q):
            raise ArithmeticError("inexact ghost division")
        return v // q

    def step(h, i, digit):
        # h[j-i] is the remaining ghost polynomial at level j >= i.
        q = 3**i
        mod = modulus // q
        f = divide(h[0], q)
        f[0] = (f[0] + digit) % mod
        a = digit
        out = []
        for value in h[1:]:
            f = cube(f, mod)
            a = a**3 % mod
            row = value - q*f
            row[0] += q*a
            out.append(row % modulus)
        return out

    def order(v, j):
        nz = np.flatnonzero(divide(v, 3**j) % 3)
        if not nz.size:
            raise ArithmeticError("unresolved local order, increase the truncation")
        return int(nz[0])

    def visit(h, i, prefix):
        if i == width + 1:
            orders[prefix, 0] = order(h[0], i)
            orders[prefix, 1] = order(step(h, i, 1)[0], i+1)
            return
        for digit in range(3):
            visit(step(h, i, digit), i+1, prefix + digit*3**(i-1))

    x = np.zeros(terms, dtype=np.int64)
    x[:2] = place, 1
    y = x.copy()
    y[0] += 1
    h = []
    for _ in range(top):
        x, y = cube(x, modulus), cube(y, modulus)
        row = x - y
        row[0] += 1
        h.append(row % modulus)
    visit(h, 1, 0)
    return orders


@lru_cache(maxsize=3)
def _pass_bits(width):
    terms = 256 if width == 6 else 128
    d, new_d = _orders(width, 0, terms).T
    e, new_e = _orders(width, 1, terms).T
    return (d*new_e == e*new_d).astype(np.int64)


def partner(n=81, *, ordinary=False, gram=False):
    """Return a small dense binary partner table or its integer Gram matrix."""
    n = index(n)
    if ordinary:
        if n != 81:
            raise ValueError("ordinary archived table has size 81")
        table = np.loadtxt(DATA / "7000.csv", delimiter=",", dtype=np.int64)
    else:
        if n not in (81, 243, 729):
            raise ValueError("choose 81, 243 or 729 for the modular replay")
        width = {81: 4, 243: 5, 729: 6}[n]
        ids = np.arange(n, dtype=np.int64)
        table = _pass_bits(width)[np.multiply.outer(ids, ids) % n]
    return table @ table.T if gram else table


def _ratio(num, den):
    """Encode the degree-one coefficient first in the base-three key."""
    out = np.zeros(len(num), dtype=np.int64)
    coeff = num.copy()
    for k in range(1, num.shape[1]):
        for j in range(1, k):
            coeff[:, k] -= den[:, j] * coeff[:, k-j]
        coeff[:, k] %= 3
        out = 3*out + coeff[:, k]
    return out


def _word_keys(length, depth):
    """Compute all word matrices using two raw pair updates per sign block."""
    n = 4**length
    mat = np.zeros((n, depth+1, 2, 2), dtype=np.int64)
    mat[:, 0] = np.eye(2, dtype=np.int64)
    ids = np.arange(n)
    for site in reversed(range(length)):
        # A, B, C, D are 2111, 2112, 2211 and 2212, read from the left.
        letter = (ids // 4**site) % 4
        for a, b, c in ((2, 2, letter//2 + 1), (1, 1, letter % 2 + 1)):
            # Left multiplication by I + z * (1,b)^T (a-c*b*b,c*b).
            row = np.stack((a-c*b*b, c*b), axis=1)
            delta = np.array([1, b])[None, :, None] * row[:, None, :]
            mat[:, 1:] = (mat[:, 1:] + delta[:, None] @ mat[:, :-1]) % 3
    lower = mat[:, :, 1, 0]
    return _ratio(lower, mat[:, :, 0, 0]), _ratio(-lower, mat[:, :, 1, 1])


class _Graded:
    """One plus the number of common initial trits of two slope keys."""

    def __init__(self, rows, cols, depth):
        self.shape = len(rows), len(cols)
        self.rows, self.cols = rows, cols
        self.depth = depth

    def __getitem__(self, ij):
        i, j = ij
        x, y = int(self.rows[i]), int(self.cols[j])
        return sum(x // 3**k == y // 3**k for k in range(self.depth + 1))

    def __matmul__(self, vector):
        values = np.asarray(vector, dtype=object)
        if values.shape != (self.shape[1],):
            raise ValueError("one integer per column required")
        values = np.fromiter(map(index, values), dtype=object)
        result = np.zeros(self.shape[0], dtype=object)
        # Group the weights at each level. No matrix enumeration.
        for k in range(self.depth + 1):
            bins = np.zeros(3**(self.depth-k), dtype=object)
            np.add.at(bins, self.cols // 3**k, values)
            result += bins[self.rows // 3**k]
        return result


def slopes(length=5, depth=5, *, seed=35, opposite=False):
    """Return a shuffled graded similarity. Set seed=None for lexical order.

    Both axes use the same permutation of length-L words over A through D.
    By default each axis uses P(w)=g_w(0). With opposite=True the column
    axis uses Q(w)=g_w^{-1}(0), giving the oriented cancellation thresholds.
    """
    length, depth = index(length), index(depth)
    if not 1 <= length <= 8 or not 1 <= depth <= 9:
        raise ValueError("control supports lengths 1..8 and depths 1..9")
    p, q = _word_keys(length, depth)
    if seed is not None:
        order = np.random.default_rng(seed).permutation(len(p))
        p, q = p[order], q[order]
    return _Graded(p, q if opposite else p, depth)
