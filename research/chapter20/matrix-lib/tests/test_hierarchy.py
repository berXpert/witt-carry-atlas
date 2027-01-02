"""Exact checks against dense prefix kernels and a depth-100 algebra."""
from dataclasses import FrozenInstanceError
from fractions import Fraction
from itertools import product
import unittest

import numpy as np

from wittmatrix.hierarchy import Hierarchy


def dense(h):
    return np.asarray([[h[i, j] for j in range(h.shape[0])]
                       for i in range(h.shape[0])], dtype=object)


def oracle(coeff):
    keys = list(product(range(3), repeat=len(coeff)-1))
    return np.asarray([[sum(c for k, c in enumerate(coeff) if x[:k] == y[:k])
                        for y in keys] for x in keys], dtype=object)


class HierarchyTests(unittest.TestCase):
    def test_exact_dense(self):
        for a, b in [
            ([3], [5]),
            ([1, -2, 3, 5], [2, -1, -3, 1]),
            ([Fraction(4, 3), Fraction(-2, 5), 2], [1, -3, -2]),
            ([2**100, 1, 1], [2**75, 1, -2]),
        ]:
            h, g = Hierarchy(a), Hierarchy(b)
            x, y = oracle(a), oracle(b)
            v = np.array([Fraction(i, 7) for i in range(len(x))], dtype=object)
            self.assertIs(h.T, h)
            self.assertEqual(h.trace(), np.trace(x))
            np.testing.assert_array_equal(dense(h), x)
            np.testing.assert_array_equal(dense(h @ g), x @ y)
            np.testing.assert_array_equal(h @ v, x @ v)
            np.testing.assert_array_equal(dense(h ** 0), np.eye(len(x), dtype=int))
            np.testing.assert_array_equal(dense(h ** 5), np.linalg.matrix_power(x, 5))
            np.testing.assert_array_equal(dense(h.inverse()) @ x, np.eye(len(x), dtype=int))
            np.testing.assert_array_equal(h ** -2 @ ((h @ h) @ v), v)

    def test_modular(self):
        a, b = (1, 2, 1), (-2, 4, 5)
        x, y = oracle(a), oracle(b)
        v = list(range(9))
        for modulus in [3, 9, 25, 12, 2**79 + 1]:
            h = Hierarchy(a, modulus=modulus)
            g = Hierarchy(b, modulus=modulus)
            np.testing.assert_array_equal(dense(h @ g), (x @ y) % modulus)
            np.testing.assert_array_equal(h @ v, (x @ v) % modulus)
            for exponent in [3, 12, 28]:
                expected = np.linalg.matrix_power(y, exponent) % modulus
                np.testing.assert_array_equal(dense(g ** exponent), expected)
            if modulus == 12:
                with self.assertRaises(ValueError):
                    h.inverse()
            else:
                np.testing.assert_array_equal(dense(h.inverse()) @ x % modulus,
                                              np.eye(9, dtype=int))

    def test_depth_100(self):
        values = tuple(range(1, 102))
        h = Hierarchy(values)
        self.assertEqual(h.shape, (3**100, 3**100))
        self.assertEqual(h[0, 3**100-1], 1)
        self.assertEqual(h[0, 1], sum(values[:-1]))
        self.assertEqual(h @ h.inverse(), h ** 0)
        self.assertEqual((h @ h)[0, 0], sum(
            2 * 3**(99-k) * sum(values[:k+1])**2 for k in range(100)
        ) + sum(values)**2)
        for modulus in (3, 9, 27, 81):
            op = Hierarchy(values, modulus=modulus)
            self.assertEqual(op @ op.inverse(), op ** 0)
            scalar = pow(values[-1], modulus, modulus)
            self.assertEqual((op ** modulus).coefficients, (0,)*100 + (scalar,))

        for leaf in (0, 3, 7):
            op = Hierarchy((1, 2, leaf), modulus=27)
            ref = dense(op)
            out = np.eye(9, dtype=object)
            for bit in bin(10**12)[2:]:
                out = out @ out % 27
                if bit == "1":
                    out = out @ ref % 27
            np.testing.assert_array_equal(dense(op ** (10**12)), out)

    def test_fixed_width_and_guards(self):
        x = np.int64(2**62)
        h = Hierarchy([x, x])
        self.assertEqual((h @ h)[0, 0], 6 * (2**62)**2)
        self.assertEqual((h @ np.full(3, x))[0], 4 * (2**62)**2)
        with self.assertRaises(FrozenInstanceError):
            h.modulus = 7
        with self.assertRaises(IndexError):
            h[0, -1]
        with self.assertRaises(ValueError):
            Hierarchy([])
        with self.assertRaises(TypeError):
            Hierarchy([0.5, 1])
        with self.assertRaises(TypeError):
            Hierarchy([Fraction(2, 3), 1], modulus=3)
        with self.assertRaises(ValueError):
            Hierarchy([2], modulus=1)
        with self.assertRaises(ValueError):
            h @ Hierarchy([1, 2, 3])
        with self.assertRaises(ValueError):
            h @ Hierarchy([1, 2], modulus=3)
        with self.assertRaises(ValueError):
            h @ [1, 2]
        with self.assertRaises(ValueError):
            Hierarchy([1, -3]).inverse()
        with self.assertRaises(ValueError):
            Hierarchy([1, 0], modulus=3).inverse()


if __name__ == "__main__":
    unittest.main()
