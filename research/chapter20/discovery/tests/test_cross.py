"""Two-sided recovery, including duplicated keys and opposite orderings."""
import unittest

import numpy as np

from wittdiscover.cross import fit_cross
from wittdiscover.tree import MAX_ROWS


class CrossTests(unittest.TestCase):
    def test_independent_populations(self):
        rng = np.random.default_rng(58)
        for m in [1, 2, 3, 4]:
            count = 3**m
            rows = rng.permutation(np.r_[np.arange(count), rng.integers(count, size=2*count)])
            cols = rng.permutation(np.r_[np.arange(count), rng.integers(count, size=2*count)])
            n = len(rows)
            ref = np.full((n, n), -4, dtype=object)
            for k in range(1, m+1):
                stride = 3**(m-k)
                ref += 3**k*(rows[:, None]//stride == cols//stride).astype(object)

            calls = set()

            def get(i, j):
                self.assertNotIn((i, j), calls)
                calls.add((i, j))
                return ref[i, j]

            model = fit_cross(n, get)
            self.assertEqual(model.kind, "cross-tree")
            self.assertEqual(model.shape, (n, n))
            self.assertEqual(model.slots, 2*n + 3*count-1)
            self.assertLessEqual(len(calls), 4*n*(n - 1).bit_length())
            if m == 4:
                self.assertLess(len(calls), n*n // 10)
            rev = model.T
            for i, j in np.ndindex(ref.shape):
                self.assertEqual(model[i, j], ref[i, j])
                self.assertEqual(rev[j, i], ref[i, j])
            v = [2**90 - i for i in range(n)]
            np.testing.assert_array_equal(model @ v, ref @ v)
            np.testing.assert_array_equal(rev @ v, ref.T @ v)

    def test_complete_tree_probe_law(self):
        # For n=3**m distinct keys the first pivot costs 2*n-1. It leaves
        # one pair of sibling subtrees of each height j<m. A paired bucket
        # costs 2*3**j + 2*C_j. Thus C_(m+1) = 3*C_m + 2*3**(m+1).
        rng = np.random.default_rng(35)
        for m in range(8):
            n = 3**m
            rows = rng.permutation(n).tolist()
            cols = rng.permutation(n).tolist()
            calls = set()

            def get(i, j):
                calls.add((i, j))
                a, b, k = rows[i], cols[j], m
                while a != b:
                    a, b, k = a//3, b//3, k-1
                return k + 1

            model = fit_cross(n, get)
            self.assertEqual(len(calls), n*(2*m + 1))
            self.assertEqual(model.slots, 5*n - 1)
            self.assertTrue(all(x == (3*n - 1)//2 for x in model @ ([1]*n)))

    def test_missing_mate_and_limits(self):
        self.assertEqual(fit_cross(1, lambda i, j: 5)[0, 0], 5)
        self.assertIsNone(fit_cross(MAX_ROWS + 1, self.fail))
        self.assertIsNone(fit_cross(32, lambda i, j: int(i % 3 == j % 2)))
        n = 256
        calls = []

        def diagonal(i, j):
            calls.append((i, j))
            return int(i == j)

        self.assertIsNone(fit_cross(n, diagonal))
        self.assertLessEqual(len(calls), 4*n*(n - 1).bit_length())


if __name__ == "__main__":
    unittest.main()
