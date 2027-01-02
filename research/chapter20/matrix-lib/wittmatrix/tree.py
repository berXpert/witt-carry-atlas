"""Nested prefix kernels on lexicographically ordered ternary keys.

An order-m kernel adds coefficient k if two keys agree through k trits,
including the root k=0. A level contains 3**k adjacent subtree masses.
"""
from math import isfinite

import numpy as np


def _number(x):
    if type(x) is int or isinstance(x, np.integer):
        return int(x)
    if isinstance(x, (float, np.floating)):
        if isfinite(x):
            return float(x)
        raise ValueError("expected a finite number")
    raise TypeError("expected integer or real data")


def _coefficients(coeff):
    values = tuple(_number(x) for x in coeff)
    if len(values) < 2:
        raise ValueError("include the root and at least one trit level")
    return values


def _vector(values, size, floating):
    data = values if isinstance(values, np.ndarray) else np.asarray(values, dtype=object)
    if data.shape != (size,):
        raise ValueError(f"expected a vector with {size} bins")
    if data.dtype.kind == "O":
        if not all(type(v) is int for v in data):
            data = np.array([_number(v) for v in data], dtype=object)
            floating = floating or any(type(v) is float for v in data)
    elif data.dtype.kind not in "iuf":
        raise TypeError("expected integer or real bins")
    if floating or data.dtype.kind == "f":
        result = data.astype(np.float64, copy=False)
        if not np.isfinite(result).all():
            raise ValueError("expected finite bins")
        return result
    # Never accumulate into a fixed-width integer.
    return data.astype(object, copy=False)


def _levels(values, *profiles):
    floating = any(type(c) is float for profile in profiles for c in profile)
    bins = _vector(values, 3**(len(profiles[0])-1), floating)
    layers = [bins]
    while layers[-1].size > 1:
        layers.append(layers[-1].reshape(-1, 3).sum(axis=1))
    return layers[::-1]


def apply(bins, coeff):
    """Apply a prefix kernel in linear time, exactly for integer inputs."""
    coeff = _coefficients(coeff)
    with np.errstate(over="raise", invalid="raise"):
        layers = _levels(bins, coeff)
        out = coeff[0] * layers[0]
        for weight, mass in zip(coeff[1:], layers[1:]):
            out = np.repeat(out, 3) + weight * mass
        return out


class ProductIndex:
    """Query H_left diag(mass) H_right in O(depth) per entry.

    cells counts stored subtree masses, excluding the two coefficient lists.
    """

    def __init__(self, mass, left, right):
        self._left = _coefficients(left)
        self._right = _coefficients(right)
        if len(self._left) != len(self._right):
            raise ValueError("coefficient lists have different depths")
        with np.errstate(over="raise", invalid="raise"):
            self._layers = _levels(mass, self._left, self._right)
        # A caller changing the leaves must not invalidate the ancestors.
        self._layers[-1] = self._layers[-1].copy()
        self._size = self._layers[-1].size
        self.cells = sum(layer.size for layer in self._layers)

    def entry(self, x, y):
        """Intersect two nested paths, charging equal depths to the left."""
        x, y = _number(x), _number(y)
        if not isinstance(x, int) or not isinstance(y, int):
            raise TypeError("expected integer keys")
        if not (0 <= x < self._size and 0 <= y < self._size):
            raise IndexError("key outside tree")
        total = left_sum = right_sum = 0
        stride = self._size
        for layer, a, b in zip(self._layers, self._left, self._right):
            i, j = x // stride, y // stride
            if i == j:
                right_sum += b
            total += a * right_sum * layer.item(i) + b * left_sum * layer.item(j)
            if i == j:
                left_sum += a
            stride //= 3
        if isinstance(total, float) and not isfinite(total):
            raise OverflowError("nonfinite product entry")
        return total


def _solver_inputs(counts, rhs_bins, coeff, shift):
    shift = float(_number(shift))
    coeff = tuple(float(c) for c in _coefficients(coeff))
    if shift <= 0 or min(coeff) < 0:
        raise ValueError("require positive shift and nonnegative coefficients")
    size = 3**(len(coeff)-1)
    with np.errstate(over="raise", invalid="raise", divide="raise"):
        counts = _vector(counts, size, True)
        rhs = _vector(rhs_bins, size, True)
        if np.any(counts < 0) or np.any(counts != np.floor(counts)):
            raise ValueError("counts must be nonnegative integers")
        if np.any((counts == 0) & (rhs != 0)):
            raise ValueError("an empty bin must have zero right-hand-side sum")
    return counts, rhs, coeff, shift


def solve(counts, rhs_bins, coeff, shift):
    """Return float64 potentials for (shift I + U H U.T) x = b.

    counts and rhs_bins are U.T @ ones and U.T @ b. For word i with
    key k, recover its solution as (b[i] - potential[k]) / shift.
    """
    counts, rhs, coeff, shift = _solver_inputs(counts, rhs_bins, coeff, shift)
    with np.errstate(over="raise", invalid="raise", divide="raise"):
        # With external potential t, the subtree sum is F - G*t.
        # Its own potential is c times that sum, so eliminate it locally.
        f, g = rhs / shift, counts / shift
        paths = []
        for c in reversed(coeff):
            divisor = 1 + c * g
            f, g = f / divisor, g / divisor
            paths.append((1 / divisor, c * f))
            if f.size > 1:
                f = f.reshape(-1, 3).sum(axis=1)
                g = g.reshape(-1, 3).sum(axis=1)

        # Pass t/(1+c*G) + c*F/(1+c*G) to the three children.
        potential = paths[-1][1]
        for scale, offset in reversed(paths[:-1]):
            potential = np.repeat(potential, 3) * scale + offset
        return potential


def solve_means(counts, rhs_bins, coeff, shift):
    """Return the mean solution per occupied bin, zero on empty bins.

    Track the difference between each subtree's effective input and the
    inherited potential directly. Subtracting a solved potential from the
    original input instead would erase small answers at high multiplicity.
    """
    counts, rhs, coeff, shift = _solver_inputs(counts, rhs_bins, coeff, shift)
    with np.errstate(over="raise", invalid="raise", divide="raise"):
        g = counts / shift
        mu = np.divide(rhs, counts, out=np.zeros_like(rhs), where=counts > 0)
        paths, offsets = [], []
        for c in reversed(coeff):
            # A subtree with response G*(mu-t) to an inherited potential t
            # now responds with G/(1+c*G) times the same difference.
            # Split large divisors so c*G need not fit in a float.
            scale = np.where(g > 1, max(c, 1.0), 1.0)
            divisor = 1 / scale + (c / scale) * g
            g = (g / divisor) / scale
            paths.append((mu, divisor, scale, c*g))
            if mu.size == 1:
                break

            child = mu.reshape(-1, 3)
            weights = g.reshape(-1, 3)
            g = weights.sum(axis=1)
            share = np.divide(weights, g[:, None], out=np.zeros_like(weights),
                              where=g[:, None] > 0)
            # Pair differences preserve tiny corrections even when a dominant
            # child's mean and its parent's round to the same float.
            differences = child[:, :, None] - child[:, None, :]
            offset = np.einsum("ijk,ik->ij", differences, share)
            anchor = weights.argmax(axis=1)
            row = np.arange(g.size)
            mu = child[row, anchor] - offset[row, anchor]
            offsets.append(offset.ravel())

        # Select the less cancellation-prone subtraction on each edge.
        # Keep the potential as a convex combination for very disparate means.
        delta = mu
        inherited = np.zeros(1)
        for mu, divisor, scale, gain in reversed(paths):
            if mu.size > 1:
                offset = offsets.pop()
                delta = np.repeat(delta, 3)
                inherited = np.repeat(potential, 3)
                use_raw = np.maximum(abs(mu), abs(inherited)) < np.maximum(abs(offset), abs(delta))
                delta = np.where(use_raw, mu - inherited, offset + delta)
            potential = gain*mu + (inherited / divisor) / scale
            delta = (delta / divisor) / scale
        return np.divide(delta, shift, out=np.zeros_like(delta), where=counts > 0)
