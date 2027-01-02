"""Dense and unlistable controls for integer tensor-product proposals."""
from functools import reduce
from math import prod
import unittest

import numpy as np

from wittdiscover.kron import Kronecker, fit


def dense(factors):
    return reduce(np.kron, [np.array(f, dtype=object) for f in factors])


class KronTests(unittest.TestCase):
    def test_mixed_radices(self):
        rng = np.random.default_rng(35)
        for sizes in [(2, 3), (3, 4, 2), (7, 5), (3, 3, 3), (2, 8), (2, 9)]:
            factors = [rng.integers(-10, 10, (r, r)) for r in sizes]
            factors[0][0, 0] = 0
            factors[0][0, 1] = -7
            a = dense(factors)
            n = len(a)
            i, j = np.argwhere(a)[0]
            k = fit(n, lambda i, j: a[i, j], [(0, 0), (i, j)])
            self.assertIsNotNone(k, sizes)
            self.assertEqual(k.kind, "kronecker")
            self.assertEqual(k.shape, (n, n))
            self.assertEqual(k.slots, sum(r*r for r in sizes))
            np.testing.assert_array_equal(dense(k.factors), a)
            np.testing.assert_array_equal(dense(k.T.factors), a.T)
            np.testing.assert_array_equal(dense((k @ k.T).factors), a @ a.T)
            v = rng.integers(-10, 10, n)
            np.testing.assert_array_equal(k @ v, a @ v)
            weights = [rng.integers(-10, 10, r) for r in k.radices]
            np.testing.assert_array_equal(dense(k.apply_factors(weights)), a @ dense(weights))

    def test_sparse_composite(self):
        # Neither far corners nor slices of single bits see the middle
        # 4x4 interaction. An isolated two-digit probe catches it.
        factors = [[[-1, 0, 1], [0, 1, 1], [-1, 1, -1]],
                   [[-1, 0, -1, 0], [0, -1, 1, -1], [1, 0, 1, 1], [1, 1, -1, 0]],
                   [[1, 1], [0, 0]]]
        a = dense(factors)
        k = fit(len(a), lambda i, j: a[i, j], [(0, 0)])
        self.assertEqual(k.radices, (3, 4, 2))
        np.testing.assert_array_equal(dense(k.factors), a)

    def test_large(self):
        # A=[[0,2],[-3,5]] to the 128-fold tensor power. Evaluate via
        # bit counts, independently of digit slicing and normalization.
        n = 2**128
        calls = set()

        def oracle(i, j):
            self.assertNotIn((i, j), calls)
            calls.add((i, j))
            if (i | j) != n-1:
                return 0
            count = lambda x: bin(x).count("1")
            return 2**count(j & ~i) * (-3)**count(i & ~j) * 5**count(i & j)

        k = fit(n, oracle, [(0, 0), (n-1, 0)])
        self.assertLessEqual(len(calls), 432)
        self.assertEqual(k.shape, (n, n))
        self.assertEqual(k.slots, 512)
        self.assertEqual(k[0, n-1], 2**128)
        self.assertEqual(k[1, 1], 0)
        g = k @ k.T
        self.assertEqual(g[0, n-1], 10**128)
        self.assertEqual(g[n-1, n-1], 34**128)
        self.assertEqual(g[n-1, 1], 34 * 10**127)
        y = k.apply_factors([(1, -1)]*128)
        # Factor signs can move between sites. Compare full vector values.
        self.assertEqual(prod(v[0] for v in y), (-2)**128)
        self.assertEqual(prod(v[1] for v in y), (-8)**128)
        self.assertEqual(y[0][1]*prod(v[0] for v in y[1:]), (-8)*(-2)**127)

    def test_exact_np_scalars_and_rejections(self):
        big = np.int64(2**62)
        a = Kronecker([[[big, big], [0, big]], [[-2, 0], [0, 1]]])
        self.assertEqual(a[0, 0], -(2**63))
        self.assertEqual((a @ a.T)[0, 0], 2**127)
        self.assertEqual((a @ [big, 0, big, 0])[0], -(2**126))
        self.assertIsNone(fit(13, lambda i, j: 1, [(0, 0)]))
        self.assertIsNone(fit(16, lambda i, j: 0, [(0, 0), (1, 2)]))
        self.assertIsNone(fit(16, lambda i, j: 1+i+j, [(0, 0)]))
        with self.assertRaises(IndexError):
            a[0, 4]
        with self.assertRaises(IndexError):
            a[-1, 0]
        with self.assertRaises(ValueError):
            a @ [1]
        with self.assertRaises(ValueError):
            a @ Kronecker([np.eye(4, dtype=int)])
        with self.assertRaises(ValueError):
            a.apply_factors([(1, 2)])
        with self.assertRaises(TypeError):
            fit(16, lambda i, j: 1.25, [(0, 0)])
        with self.assertRaisesRegex(RuntimeError, "budget"):
            fit(16, lambda i, j: (_ for _ in ()).throw(RuntimeError("budget")), [(0, 0)])


if __name__ == "__main__":
    unittest.main()
