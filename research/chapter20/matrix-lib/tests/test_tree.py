"""Dense oracles for the ternary tree operations."""
import unittest
from itertools import product

import numpy as np

from wittmatrix.tree import ProductIndex, apply, solve, solve_means


def dense(coeff):
    trits = np.array(list(product(range(3), repeat=len(coeff)-1)))
    common = np.cumprod(trits[:, None] == trits[None, :], axis=2).sum(axis=2)
    partial = [sum(coeff[:k+1]) for k in range(len(coeff))]
    return np.asarray(partial)[common]


class TreeTests(unittest.TestCase):
    def test_integer_product_and_apply(self):
        rng = np.random.default_rng(62)
        for m in (1, 2, 3, 4):
            n = 3**m
            a, b = rng.integers(-5, 6, (2, m+1)).tolist()
            mass = rng.integers(-20, 21, n)
            h, k = dense(a), dense(b)
            np.testing.assert_array_equal(apply(mass, a), h @ mass)
            ref = (h * mass) @ k
            index = ProductIndex(mass, a, b)
            self.assertEqual(index.cells, (3*n - 1) // 2)
            for i, j in product(range(n), repeat=2):
                self.assertEqual(index.entry(i, j), ref[i, j])

    def test_large_exact_and_input_mutation(self):
        n = 2**62
        mass = np.array([np.int64(n), n, 2**128], dtype=object)
        a, b = (np.int64(n), 1), (1, 2)
        index = ProductIndex(mass, a, b)
        expected = 3*n*(n+1) + n*n + n*2**128
        self.assertEqual(apply(mass, a)[0], n*(2*n+2**128)+n)
        mass[:] = 0
        self.assertIs(type(index.entry(0, 0)), int)
        self.assertEqual(index.entry(0, 0), expected)

    def test_float_and_mixed(self):
        mass = np.arange(9) - 3
        a, b = (1, -2, 1), (1.5, 0.0, -2.2)
        idx = ProductIndex(mass, a, b)
        ref = (dense(a) * mass) @ dense(b)
        out = [[idx.entry(i, j) for j in range(9)] for i in range(9)]
        np.testing.assert_allclose(out, ref, atol=1e-12)
        np.testing.assert_allclose(apply(mass.astype(float), b), dense(b) @ mass)

    def test_shifted_solve(self):
        rng = np.random.default_rng(35)
        # Duplicated labels and empty subtrees.
        ids = rng.integers(0, 15, 50)
        rhs = rng.normal(size=ids.size)
        counts = np.bincount(ids, minlength=27)
        sums = np.bincount(ids, weights=rhs, minlength=27)
        for coeff in [(1, 3, 9, 27), (0, 2, 0, 1), (0, 0, 0, 0)]:
            for shift in (0.25, 4.0):
                pot = solve(counts, sums, coeff, shift)
                self.assertEqual(pot.dtype, np.float64)
                ref = shift*np.eye(len(ids)) + dense(coeff)[np.ix_(ids, ids)]
                np.testing.assert_allclose((rhs - pot[ids]) / shift,
                                           np.linalg.solve(ref, rhs), atol=1e-11)

                x = np.linalg.solve(ref, rhs)
                expected = np.bincount(ids, weights=x, minlength=len(counts)) / np.maximum(counts, 1)
                actual = solve_means(counts, sums, coeff, shift)
                np.testing.assert_allclose(actual, expected, atol=1e-11)
                self.assertTrue(np.all(actual[counts == 0] == 0))

    def test_large_population_means(self):
        n = 2**128
        cases = [
            ([n, 1, 0], [n, 2, 0], [0, 1], [1/(1+n), 1, 0]),
            ([n, 1, 0], [n, 3, 0], [1, 0], [-1/(2+n), 2, 0]),
            ([n]*3, [n]*3, [1, 1], [1/(1+4*n)]*3),
            ([n, 2, 0], [n*1e90, 2, 0], [0, 1e290], [1e-200/n, 5e-291, 0]),
            ([n]*9, [n]*9, [1, 3, 9], [1/(1+27*n)]*9),
            ([0]*3, [0]*3, [1, 1], [0]*3),
        ]
        for counts, sums, coeff, expected in cases:
            sol = solve_means(counts, sums, coeff, 1)
            np.testing.assert_allclose(sol, expected, rtol=1e-14, atol=0)

    def test_rejections(self):
        for arg in [[], [1, 2], [1, np.nan, 2], np.ones((3, 1)), [1, 1j, 0]]:
            with self.assertRaises((TypeError, ValueError)):
                apply(arg, (1, 1))
        with self.assertRaises(ValueError):
            ProductIndex([1]*3, (1, 0), (1, 2, 3))
        idx = ProductIndex([1]*3, (1, 1), (2, 1))
        for key in [-1, 3]:
            with self.assertRaises(IndexError):
                idx.entry(0, key)
        with self.assertRaises(TypeError):
            idx.entry(0.0, 0)
        for shift in [0, -1, np.inf]:
            with self.assertRaises(ValueError):
                solve([1]*3, [1]*3, (1, 1), shift)
        with self.assertRaises(ValueError):
            solve([1]*3, [1]*3, (1, -1), 1)
        for bad_counts in [[0, 1, 1], [-1, 1, 1], [1.5, 1, 1]]:
            with self.assertRaises(ValueError):
                solve(bad_counts, [1]*3, (1, 0), 1)
        with self.assertRaises(FloatingPointError):
            solve([1]*3, [1e300]*3, (1, 0), 1e-100)
        with self.assertRaises(OverflowError):
            solve([2**2000]*3, [1]*3, (1, 0), 1)


if __name__ == "__main__":
    unittest.main()
