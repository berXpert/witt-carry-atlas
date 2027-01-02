"""Chapter 20 implicit cancellation operators. Keys are big-endian slope trits."""
import numpy as np

# Coefficients of z and z^2 in row-major order, from Witt-tensor.md §1.
LETTERS = (
    ((1, 0, -1, -1), (-1, 1, -1, 1)),    # 2111
    ((0, 1, 1, 0), (0, 0, 0, 0)),        # 2112
    ((0, -1, 0, 0), (0, -1, 0, -1)),     # 2211
    ((-1, 0, -1, 1), (0, 0, 0, 0)),      # 2212
)


def permutations(m):
    """Apply (c+d*x)/(a+b*x) to all slopes x in parallel."""
    grid = np.arange(3**m, dtype=np.int32)
    x = [np.zeros_like(grid)] + [grid // 3**i % 3 for i in reversed(range(m))]
    steps = []
    for letter in LETTERS:
        top, y = [1], [0]
        code = np.zeros_like(grid)
        for k in range(1, m + 1):
            den = 0
            num = x[k].copy()
            for j, (a, b, c, d) in enumerate(letter, 1):
                if j <= k:
                    den += a * (k == j) + b * x[k - j]
                    num += c * (k == j) + d * x[k - j]
            top.append(den % 3)
            y.append((num - sum(top[i]*y[k-i] for i in range(1, k))) % 3)
            code = code * 3 + y[k]
        steps.append(code)
    return np.array(steps)


class Plan:
    """One table for every word length at a fixed precision m."""

    def __init__(self, m):
        if not isinstance(m, int) or not 1 <= m <= 12:
            raise ValueError("this implementation supports depths 1 through 12")
        self.m = m
        self.size = 3**m
        self.forward = permutations(m)
        self.backward = np.empty_like(self.forward)
        positions = np.arange(self.size, dtype=np.int32)
        for i, targets in enumerate(self.forward):
            self.backward[i, targets] = positions
            if not np.array_equal(self.backward[i, targets], positions):
                raise ArithmeticError("letter did not permute slopes")

    def key(self, word, suffix=False):
        steps = self.backward if suffix else self.forward
        k = 0
        for letter in (reversed(word) if suffix else word):
            k = steps["ABCD".index(letter), k]
        return int(k)

    def keys(self, length, suffix=False):
        """Explicit mode only. All keys in lexicographic ABCD order."""
        if length < 0:
            raise ValueError("negative length")
        steps = self.backward if suffix else self.forward
        out = np.zeros(1, dtype=np.int32)
        for _ in range(length):
            # Append on the prefix side, prepend on the suffix side.
            out = steps[:, out].flatten(order="C" if suffix else "F")
        return out

    def factor_bins(self, factors, suffix=False):
        """Exact integer weights w(word)=product of one factor per site."""
        factors = np.asarray(factors, dtype=object)
        if factors.ndim != 2 or factors.shape[1] != 4:
            raise ValueError("expected length by four weights")
        preimages = self.forward if suffix else self.backward
        bins = np.zeros(self.size, dtype=object)
        bins[0] = 1
        for row in (factors[::-1] if suffix else factors):
            if not all(isinstance(a, (int, np.integer)) for a in row):
                raise TypeError("use integer factors")
            updated = np.zeros_like(bins)
            for weight, src in zip(row, preimages):
                w = int(weight)
                if w:
                    updated += bins[src] if w == 1 else bins[src] * w
            bins = updated
        return bins


def group(keys, values, size):
    """Signed integer sums with conservative automatic promotion past int64."""
    values = np.asarray(values)
    if values.shape != keys.shape or values.dtype.kind not in "iuO":
        raise ValueError("supply one integer per word")
    if values.dtype.kind == "O":
        if not all(isinstance(x, (int, np.integer)) for x in values):
            raise TypeError("expected integers")
        values = np.array([int(x) for x in values], dtype=object)
    else:
        bound = max(abs(int(values.min(initial=0))), abs(int(values.max(initial=0))))
        dtype = object if bound * values.size >= 2**63 else np.int64
        values = values.astype(dtype, copy=False)
    bins = np.zeros(size, dtype=values.dtype)
    np.add.at(bins, keys, values)
    return bins


def ancestors(bins):
    """Return levels of a ternary sum tree, starting at the root."""
    levels = [np.asarray(bins)]
    while levels[-1].size > 1:
        levels.append(levels[-1].reshape(-1, 3).sum(axis=1))
    return levels[::-1]


def profile(bins, coefficients):
    """Action of sum_k c[k] K_k, where K_k tests agreement through k."""
    levels = ancestors(np.asarray(bins, dtype=object))
    if len(levels) != len(coefficients):
        raise ValueError("expected one coefficient per level, including zero")
    result = levels[0] * int(coefficients[0])
    for counts, c in zip(levels[1:], coefficients[1:]):
        result = np.repeat(result, 3) + counts * int(c)
    return result


class CrossProduct:
    """Lookup in H_a diag(w) H_b^T, even for two different row lengths."""

    def __init__(self, middle_bins, a, b):
        self.levels = ancestors(np.asarray(middle_bins, dtype=object))
        if len(self.levels) != len(a) or len(a) != len(b):
            raise ValueError("expected one coefficient per level")
        self.a, self.b = list(map(int, a)), list(map(int, b))

    def entry(self, x, y):
        """Charge each pair of nested subtrees to its deeper node."""
        total = a_sum = b_sum = 0
        scale = self.levels[-1].size
        for mass, a, b in zip(self.levels, self.a, self.b):
            i, j = x // scale, y // scale
            if i == j:
                b_sum += b
            total += a * mass[i] * b_sum + b * mass[j] * a_sum
            if i == j:
                a_sum += a
            scale //= 3
        return total


def solve_shifted(counts, rhs_sums, coefficients, shift):
    """Solve (shift*I + H)x = b for same-side keys, using float64.

    Returns a potential per bin. Recover x[i] as (b[i]-potential[key[i]])/shift.
    """
    if shift <= 0 or any(c < 0 for c in coefficients):
        raise ValueError("require positive shift and nonnegative kernel weights")
    f = np.asarray(rhs_sums, dtype=float) / float(shift)
    g = np.asarray(counts, dtype=float) / float(shift)
    if f.shape != g.shape or f.shape != (3**(len(coefficients)-1),):
        raise ValueError("wrong number of bins")
    levels = []
    for c in reversed(coefficients):
        divisor = 1 + c * g
        f, g = f / divisor, g / divisor
        levels.append((c, f, g))
        if f.size > 1:
            f = f.reshape(-1, 3).sum(axis=1)
            g = g.reshape(-1, 3).sum(axis=1)
    potential = np.zeros(1)
    for c, f, g in reversed(levels):
        if potential.size != f.size:
            potential = np.repeat(potential, 3)
        potential += c * (f - g * potential)
    return potential
