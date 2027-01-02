"""Hierarchical recovery from shuffled records, with no supplied labels."""
import unittest

import numpy as np

from wittdiscover.tree import fit, MAX_ROWS


class TreeTests(unittest.TestCase):
    def test_shuffled_nonuniform(self):
        rng = np.random.default_rng(35)
        # Unequal populations and a missing leaf. The two orientations
        # cover increasing similarity and decreasing distance respectively.
        keys = np.r_[rng.permutation(80), rng.integers(0, 80, size=163)]
        rng.shuffle(keys)
        n = len(keys)
        for sign in (-1, 1):
            ref = np.full((n, n), -7, dtype=object)
            for d, weight in enumerate([11, 3, 2**80, 9], 1):
                prefixes = keys // 3**(4-d)
                ref += sign*weight*(prefixes[:, None] == prefixes).astype(object)
            calls = set()

            def get(i, j):
                self.assertNotIn((i, j), calls)
                calls.add((i, j))
                return ref[i, j]

            model = fit(n, get)
            self.assertEqual(model.shape, (n, n))
            self.assertEqual(model.kind, "tree")
            self.assertIs(model.T, model)
            self.assertLess(model.slots, 5*n)
            self.assertLess(len(calls), n*n // 10)
            self.assertLessEqual(len(calls), n + 12 + 2*n*(n-1).bit_length())
            for i, j in np.ndindex(ref.shape):
                self.assertEqual(model[i, j], ref[i, j])
            v = rng.integers(2**60, 2**62, size=n)
            np.testing.assert_array_equal(model @ v, ref @ v.astype(object))
            with self.assertRaises(IndexError):
                model[-1, 0]
            with self.assertRaises(IndexError):
                model[0, n]
            with self.assertRaises(ValueError):
                model @ [1, 2]
            with self.assertRaises(TypeError):
                model @ v.astype(float)

    def test_unequal_branch_scores(self):
        # The root's children assign different scores at equal depth.
        labels = [5, 2, 1, 0, 4, 3, 5, 0, 2, 1, 1, 4]

        def get(i, j):
            x, y = labels[i], labels[j]
            if x == y:
                return 40
            return (3, 5, 17)[x//2] if x//2 == y//2 else -4

        n = len(labels)
        model = fit(n, get)
        for i, j in np.ndindex(n, n):
            self.assertEqual(model[i, j], get(i, j))

    def test_limits_and_invalid(self):
        self.assertEqual(fit(1, lambda i, j: -5)[0, 0], -5)
        self.assertIsNone(fit(MAX_ROWS + 1, self.fail))
        self.assertIsNone(fit(9, lambda i, j: i - j))
        self.assertIsNone(fit(9, lambda i, j: int(i == j == 2)))
        self.assertIsNone(fit(9, lambda i, j: abs(i-j)))
        def exhausted(i, j):
            raise RuntimeError("budget exhausted")

        with self.assertRaisesRegex(RuntimeError, "budget exhausted"):
            fit(9, exhausted)
        # A completely flat star would consume quadratic probes.
        n = 256
        calls = []

        def star(i, j):
            calls.append((i, j))
            return int(i == j)

        self.assertIsNone(fit(n, star))
        self.assertLessEqual(len(calls), n + 12 + 2*n*(n - 1).bit_length())

    def test_unseen_defect_requires_validation(self):
        n = 81
        model = fit(n, lambda i, j: 7 if {i, j} != {5, 6} else 6)
        self.assertEqual(model[5, 6], 7)


if __name__ == "__main__":
    unittest.main()
