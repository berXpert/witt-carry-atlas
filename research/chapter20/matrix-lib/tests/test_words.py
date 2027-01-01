"""Verify both orientations against independent raw sign-pair polynomials."""
from dataclasses import FrozenInstanceError
from itertools import product
from math import prod
import unittest

import numpy as np

from wittmatrix.words import Words


def raw_keys(letters, depth):
    # Apply I + z (1,b)^T (a-c*b^2,c*b) for both pairs in each letter.
    matrix = np.eye(2, dtype=np.int64)[None, :, :]
    for letter in letters:
        for a, b, c in [(2, 2, letter//2 + 1), (1, 1, letter%2 + 1)]:
            update = np.outer([1, b], [a-c*b*b, c*b])
            out = np.zeros((len(matrix)+1, 2, 2), dtype=np.int64)
            out[:-1] += matrix
            out[1:] += update @ matrix
            matrix = out % 3
    column = np.zeros((depth+1, 2, 2), dtype=np.int64)
    column[:len(matrix)] = matrix[:depth+1]

    def ratio(numerator, denominator):
        values = numerator.copy()
        for i in range(1, depth+1):
            values[i] = (values[i] - values[:i] @ denominator[i:0:-1]) % 3
        return sum(int(v)*3**(depth-j) for j, v in enumerate(values))

    return (ratio(column[:, 1, 0], column[:, 0, 0]),
            ratio(-column[:, 1, 0], column[:, 1, 1]))


class TestWords(unittest.TestCase):
    def test_orientation(self):
        for n, depth in [(0, 1), (3, 2), (4, 9), (2, 12)]:
            strings = list(product(range(4), repeat=n))
            keys = [raw_keys(w, depth) for w in strings]
            for col, side in enumerate(("prefix", "suffix")):
                axis = Words(n, depth, side)
                expected = [row[col] for row in keys]
                for i, letters in enumerate(strings):
                    word = "".join("ABCD"[x] for x in letters)
                    self.assertEqual(axis.key(i), expected[i])
                    self.assertEqual(axis.key(word), expected[i])
                if depth <= 9:
                    np.testing.assert_array_equal(axis.keys(), expected)
                    np.testing.assert_array_equal(axis.counts(),
                                                  np.bincount(expected, minlength=axis.bins))

    def test_integral_factors(self):
        weights = np.array([[2**96, -2, 1, 3], [5, 0, -8, 4], [4, -9, 5, 0]], dtype=object)
        for col, side in enumerate(("prefix", "suffix")):
            axis = Words(3, 4, side)
            expected = [0]*axis.bins
            for w in product(range(4), repeat=3):
                expected[raw_keys(w, 4)[col]] += prod(weights[i, j] for i, j in enumerate(w))
            got = axis.weighted(weights)
            self.assertEqual(got.dtype, object)
            self.assertTrue(all(type(x) is int for x in got))
            np.testing.assert_array_equal(got, expected)
            largest = np.full((3, 4), 2**63+1, dtype=np.uint64)
            self.assertEqual(axis.weighted(largest).sum(), 4**3 * (2**63+1)**3)

    def test_markov(self):
        rng = np.random.default_rng(35)
        initial = [2**80, 5, -2, 0]
        edges = rng.integers(-5, 5, (3, 4, 4))
        for col, side in enumerate(("prefix", "suffix")):
            for n in [1, 4]:
                axis = Words(n, 4, side)
                for t in [edges[:n-1], edges[0]]:
                    expected = [0]*axis.bins
                    for w in product(range(4), repeat=n):
                        weight = initial[w[0]]
                        for i, (a, b) in enumerate(zip(w, w[1:])):
                            weight *= int(t[a, b] if t.ndim == 2 else t[i, a, b])
                        expected[raw_keys(w, 4)[col]] += weight
                    np.testing.assert_array_equal(axis.markov(initial, t), expected)
            empty = Words(0, 1, side)
            np.testing.assert_array_equal(empty.markov(initial, []), [1, 0, 0])
            np.testing.assert_array_equal(empty.weighted([]), [1, 0, 0])

    def test_large_without_enumeration(self):
        for side in ["prefix", "suffix"]:
            w = Words(64, 9, side)
            self.assertEqual(w.size, 2**128)
            self.assertEqual(w.bins, 19683)
            with self.assertRaises(ValueError):
                w.keys()
            self.assertEqual(w.key(w.size - 1), w.key("D"*64))
            self.assertEqual(w.counts().sum(), w.size)
            self.assertEqual(w.counts()[0], 17288135290608003917581590322524543)
            self.assertEqual(w.weighted([[1, 2, 3, 4]]*64).sum(), 10**64)
            no_repeat = 1 - np.eye(4, dtype=int)
            self.assertEqual(Words(64, 3, side).markov([1]*4, no_repeat).sum(), 4*3**63)

    def test_cache_and_identity(self):
        w = Words(np.int64(4), np.int64(3))
        original = hash(w)
        self.assertEqual(w, Words(4, 3))
        self.assertNotEqual(w, Words(4, 3, "suffix"))
        self.assertIs(w.counts(), w.counts())
        self.assertEqual(w.counts().dtype, object)
        self.assertEqual(hash(w), original)
        with self.assertRaises(FrozenInstanceError):
            w.depth = 1
        for arr in [w.keys(), w.counts()]:
            with self.assertRaises(ValueError):
                arr[0] = 1
            with self.assertRaises(ValueError):
                arr.flags.writeable = True

    def test_errors(self):
        for args in [(-1, 3), (1, 0), (2, 13), (1, 3, "middle")]:
            with self.assertRaises(ValueError):
                Words(*args)
        for args in [(True, 3), (1, 2.0), (2.1, 1)]:
            with self.assertRaises(TypeError):
                Words(*args)
        axis = Words(2, 2)
        for bad in [-1, 16, 10**40]:
            with self.assertRaises(IndexError):
                axis.key(bad)
        for bad in ["A", "aa", "CE", "ABC"]:
            with self.assertRaises(ValueError):
                axis.key(bad)
        for bad in [0.5, False, np.bool_(True)]:
            with self.assertRaises(TypeError):
                axis.key(bad)
        for bad in [[], [[1]*4], np.zeros((2, 5))]:
            with self.assertRaises(ValueError):
                axis.weighted(bad)
        with self.assertRaises(TypeError):
            axis.weighted(np.ones((2, 4)))
        with self.assertRaises(ValueError):
            axis.markov([1]*4, np.ones((2, 4, 4), dtype=int))
        with self.assertRaises(TypeError):
            axis.markov([1]*4, np.ones((4, 4)))


if __name__ == "__main__":
    unittest.main()
