"""Checks for exact joint middle counts, modular periods and sparse action."""
import unittest
from unittest.mock import patch

import numpy as np

from wittmatrix.bridge import Bridge
from wittmatrix.words import Words


def two_trit_counts(length, modulus):
    # On x*z+y*z^2, the four fractional linear maps through z^2 are
    # (x-1,y+x), (x+1,y), (x,y), (x-1,y+2x-1). Evolve a pair synchronously,
    # without key tables, word enumeration, or a conjectured period.
    x, y = divmod(np.arange(9), 3)
    maps = [((x-1), y+x), (x+1, y), (x, y), (x-1, y+2*x-1)]
    pair = np.zeros((81, 81), dtype=np.int64)
    for a, b in maps:
        g = 3*(a % 3) + b % 3
        pair[np.arange(81), (9*g[:, None] + g).ravel()] += 1
    rows = np.eye(81, dtype=np.int64)[::9]  # start at (k,0)
    for _ in range(length):
        rows = (rows @ pair) % modulus
    return rows[:, :9]  # finish at (0,j), so Q=k and P=j


class TestBridge(unittest.TestCase):
    def test_exact_and_transpose(self):
        a, b = Words(6, 4, "prefix"), Words(6, 4, "suffix")
        bridge = Bridge(a, b)
        eye = np.eye(a.bins, dtype=np.int64)
        expected = eye[a.keys()].T @ eye[b.keys()]
        self.assertFalse(np.array_equal(expected, expected.T))
        self.assertEqual(bridge.nnz, np.count_nonzero(expected))
        self.assertEqual(bridge.residual_length, 6)
        self.assertEqual(bridge.T.left, b)
        self.assertEqual(bridge.T.right, a)
        self.assertIsNone(bridge.modulus)
        for i, j in np.ndindex(expected.shape):
            self.assertEqual(bridge.entry(i, j), expected[i, j])
            self.assertEqual(bridge.T.entry(j, i), expected[i, j])
        ints = np.array([(-2)**(100+i) for i in range(a.bins)], dtype=object)
        ints[4] = np.int64(2**62)
        real = np.linspace(-1.5, 2.25, a.bins)
        for v in (ints, real):
            reference = expected.astype(object) if v is ints else expected
            vec = np.array(list(map(int, ints)), dtype=object) if v is ints else v
            for transpose in (False, True):
                want = (reference.T if transpose else reference) @ vec
                np.testing.assert_array_equal(bridge.apply(v, transpose), want)
                np.testing.assert_array_equal(bridge.T.apply(v, not transpose), want)

    def test_direct_pair_dynamics(self):
        for length, modulus, residual in [(3, 3, 3), (29, 3, 2), (29, 9, 2),
                                          (83, 27, 2), (5, 7, 5), (0, 3, 0)]:
            with self.subTest(length=length, modulus=modulus):
                a, b = Words(length, 2, "suffix"), Words(length, 2, "prefix")
                bridge = Bridge(a, b, modulus)
                expected = two_trit_counts(length, modulus)
                self.assertEqual(bridge.residual_length, residual)
                self.assertEqual(bridge.nnz, np.count_nonzero(expected))
                if length == 3:
                    self.assertEqual(bridge.nnz, 17)
                self.assertEqual([[bridge.entry(i, j) for j in range(9)]
                                  for i in range(9)], expected.tolist())
                v = np.array([(-2)**(70+i) for i in range(9)], dtype=object)
                np.testing.assert_array_equal(bridge.apply(v), expected @ v % modulus)
                np.testing.assert_array_equal(Bridge(b, a, modulus).apply(v),
                                              expected.T @ v % modulus)

    def test_collapse_and_refusal_before_enumeration(self):
        with patch.object(Words, "keys", side_effect=AssertionError("enumerated")):
            left, right = Words(243, 9, "suffix"), Words(243, 9, "prefix")
            bridge = Bridge(left, right, 3)
            self.assertEqual((bridge.nnz, bridge.residual_length), (1, 0))
            self.assertEqual(bridge.entry(0, 0), 1)
            for modulus in (None, 2, 9, 15):
                with self.assertRaisesRegex(ValueError, "residual length"):
                    Bridge(left, right, modulus)
            with self.assertRaises(ValueError):
                Bridge(left, right, 0)
            with self.assertRaises(ValueError):
                Bridge(left, left)
            with self.assertRaises(ValueError):
                Bridge(left, Words(242, 9, "prefix"))
            with self.assertRaises(ValueError):
                Bridge(left, Words(243, 8, "prefix"))
            for args in [(-1, 0), (0, 3**9)]:
                with self.assertRaises(IndexError):
                    bridge.entry(*args)
            with self.assertRaises(TypeError):
                bridge.apply(np.zeros(bridge.left.bins))
            with self.assertRaises(ValueError):
                bridge.apply([1])

    def test_chunking_and_marginals(self):
        a, b = Words(10, 9, "suffix"), Words(10, 9, "prefix")
        bridge = Bridge(a, b)
        self.assertEqual(bridge.nnz, 1026823)
        ones = np.ones(a.bins, dtype=np.int64)
        np.testing.assert_array_equal(bridge.apply(ones), a.counts())
        np.testing.assert_array_equal(bridge.T.apply(ones), b.counts())

    def test_packed_keys_exceed_int32(self):
        a, b = Words(1, 10, "prefix"), Words(1, 10, "suffix")
        bridge = Bridge(a, b)
        self.assertTrue(any(int(i)*a.bins + int(j) >= 2**31
                            for i, j in zip(a.keys(), b.keys())))
        for i, j in zip(a.keys(), b.keys()):
            self.assertGreater(bridge.entry(i, j), 0)


if __name__ == "__main__":
    unittest.main()
