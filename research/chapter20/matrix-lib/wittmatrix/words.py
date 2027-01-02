"""The two slope-key maps on fixed-length Chapter 20 words."""
from dataclasses import dataclass
from functools import cached_property, lru_cache

import numpy as np


# I + z M_1 + z^2 M_2, in row-major order for 2111, 2112, 2211, 2212.
_LETTERS = (
    ((1, 0, -1, -1), (-1, 1, -1, 1)),
    ((0, 1, 1, 0), (0, 0, 0, 0)),
    ((0, -1, 0, 0), (0, -1, 0, -1)),
    ((-1, 0, -1, 1), (0, 0, 0, 0)),
)


def _integer(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, np.integer)):
        raise TypeError(f"{name} must be an integer")
    return int(value)


def _weights(values, shape, name):
    """Normalize NumPy scalars to avoid overflow in object arithmetic."""
    data = np.asarray(values, dtype=object)
    if shape[0] == 0 and data.shape == (0,):
        return data.reshape(shape)
    if data.shape != shape:
        raise ValueError(f"{name} must have shape {shape}")
    return np.array([_integer(x, name) for x in data.flat], dtype=object).reshape(shape)


def _readonly(array):
    array.flags.writeable = False
    return array.view()


@lru_cache(maxsize=2)
def _steps(depth):
    """Compile four slope permutations and inverses. No word enumeration."""
    states = np.arange(3**depth, dtype=np.int32)
    x = [np.zeros(len(states), dtype=np.int16)]
    x.extend((states // 3**i % 3).astype(np.int16) for i in reversed(range(depth)))
    forward = np.zeros((4, len(states)), dtype=np.int32)
    inverse = np.empty_like(forward)
    for letter, matrix in enumerate(_LETTERS):
        den, y = [1], [0]
        codes = forward[letter]
        for j in range(1, depth + 1):
            upper = 0
            lower = x[j].copy()
            for i, (a, b, c, d) in enumerate(matrix, 1):
                if i <= j:
                    upper += a * (j == i) + b * x[j-i]
                    lower += c * (j == i) + d * x[j-i]
            den.append(upper % 3)
            # Divide the lower coordinate by the upper, whose constant is one.
            y.append((lower - sum(den[i]*y[j-i] for i in range(1, j))) % 3)
            codes *= 3
            codes += y[j]
        inverse[letter, codes] = states
    return forward, inverse


def _single_key(digits, depth, suffix):
    """Apply matrices to one column without compiling all 3^depth states."""
    u, v = [1] + [0]*depth, [0]*(depth+1)
    for digit in digits:
        # Descending order preserves the previous lower coefficients.
        for j in range(depth, 0, -1):
            for i, (a, b, c, d) in enumerate(_LETTERS[digit], 1):
                if i <= j:
                    if suffix:  # adjugate represents the projective inverse
                        a, b, c, d = d, -b, -c, a
                    u[j] += a*u[j-i] + b*v[j-i]
                    v[j] += c*u[j-i] + d*v[j-i]
            u[j] %= 3
            v[j] %= 3
    code = 0
    for j in range(1, depth+1):
        v[j] = (v[j] - sum(u[i]*v[j-i] for i in range(1, j))) % 3
        code = 3*code + v[j]
    return code


@dataclass(frozen=True)
class Words:
    """Words of fixed length over ABCD mapped to truncated ternary slopes.

    Integer indices are zero-based in lexicographic order. A prefix key is
    g_word(0), a suffix key is g_word^{-1}(0). The degree-one trit is the
    most significant trit of the key. Use .size, which may exceed sys.maxsize.
    """

    length: int
    depth: int
    side: str = "prefix"

    def __post_init__(self):
        length = _integer(self.length, "length")
        depth = _integer(self.depth, "depth")
        if length < 0:
            raise ValueError("length must be nonnegative")
        if not 1 <= depth <= 12:
            raise ValueError("depth must be between 1 and 12")
        if not isinstance(self.side, str) or self.side not in ("prefix", "suffix"):
            raise ValueError("side must be 'prefix' or 'suffix'")
        object.__setattr__(self, "length", length)
        object.__setattr__(self, "depth", depth)

    @property
    def size(self):
        return 4**self.length

    @property
    def bins(self):
        return 3**self.depth

    def key(self, i):
        """Return a single key from an integer index or an uppercase ABCD word."""
        suffix = self.side == "suffix"
        if isinstance(i, str):
            if len(i) != self.length or any(c not in "ABCD" for c in i):
                raise ValueError(f"expected exactly {self.length} letters over ABCD")
            digits = ("ABCD".index(c) for c in (reversed(i) if suffix else i))
        else:
            i = _integer(i, "word index")
            if i < 0 or i.bit_length() > 2*self.length:
                raise IndexError("word index out of range")
            positions = range(self.length)
            if not suffix:
                positions = reversed(positions)
            digits = ((i >> (2*j)) & 3 for j in positions)
        return _single_key(digits, self.depth, suffix)

    def keys(self):
        """Explicit int32 keys in word order. Use key or counts above length 11."""
        if self.length > 11:
            raise ValueError("more than 4**11 keys, use key(), counts() or weighted()")
        return self._keys

    @cached_property
    def _keys(self):
        out = np.zeros(1, dtype=np.int32)
        if self.length:
            suffix = self.side == "suffix"
            steps = _steps(self.depth)[suffix]
            for _ in range(self.length):
                # A prefix appends one letter, a suffix prepends one.
                out = steps[:, out].flatten(order="C" if suffix else "F")
        return _readonly(out)

    def counts(self):
        """Cached read-only exact counts per key, without listing all words."""
        return self._counts

    @cached_property
    def _counts(self):
        # Counts sum to 4**length. Use fixed-width arithmetic only when safe.
        dtype = np.int64 if self.length <= 31 else object
        bins = np.zeros(self.bins, dtype=dtype)
        bins[0] = 1
        if self.length:
            src = _steps(self.depth)[self.side == "prefix"]
            for _ in range(self.length):
                bins = bins[src].sum(axis=0)
        return _readonly(bins.astype(object, copy=False))

    def weighted(self, factors):
        """Sum exact integer weights product_i factors[i, letter_i] per key.

        factors has shape (length, 4) in written order for either side.
        """
        rows = _weights(factors, (self.length, 4), "factors")
        bins = np.zeros(self.bins, dtype=object)
        bins[0] = 1
        if not self.length:
            return bins
        src = _steps(self.depth)[self.side == "prefix"]
        for row in (rows if self.side == "prefix" else rows[::-1]):
            updated = np.zeros_like(bins)
            for w, preimages in zip(row, src):
                if w:
                    updated += bins[preimages] if w == 1 else w*bins[preimages]
            bins = updated
        return bins

    def markov(self, initial, transitions):
        """Sum nearest-neighbor weights per key, in the original word order.

        For letters i,j,... use initial[i] * transitions[0,i,j] * ... .
        Supply (4,) and (length-1,4,4) integer arrays or one shared (4,4)
        transition. At length zero, use a shared matrix or no transitions.
        The empty word has weight one.
        """
        first = _weights(initial, (4,), "initial")
        trans = np.asarray(transitions, dtype=object)
        n = max(0, self.length - 1)
        if trans.shape == (4, 4):
            trans = np.broadcast_to(_weights(trans, (4, 4), "transitions"), (n, 4, 4))
        else:
            trans = _weights(trans, (n, 4, 4), "transitions")
        if not self.length:
            return self.counts().copy()

        suffix = self.side == "suffix"
        steps, src = _steps(self.depth)
        if suffix:
            steps, src = src, steps
        masses = np.zeros((4, self.bins), dtype=object)
        masses[np.arange(4), steps[:, 0]] = 1 if suffix else first
        # The extra index is the last processed letter. Suffix traversal
        # starts at the far end and applies the initial weight last.
        for t in (trans[::-1] if suffix else trans):
            next_mass = (t if suffix else t.T) @ masses
            masses = np.take_along_axis(next_mass, src, axis=1)
        return first @ masses if suffix else masses.sum(axis=0)
