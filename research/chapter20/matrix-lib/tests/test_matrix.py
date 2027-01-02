"""Public API tests against direct sums, including noncommuting products."""
import unittest
from unittest.mock import patch

import numpy as np

from wittmatrix import Groups, Matrix, Result, Words


def reference(a, b, coeff):
    out = np.zeros((a.size, b.size), dtype=object)
    for k, w in enumerate(coeff):
        d = 3**(a.depth - k)
        match = a.keys()[:, None] // d == b.keys()[None, :] // d
        out += match.astype(object) * w
    return out


class PublicTests(unittest.TestCase):
    def check(self, actual, expected):
        self.assertEqual(actual.shape, expected.shape)
        np.testing.assert_array_equal(actual.to_dense(), expected)
        np.testing.assert_array_equal(actual.T.to_dense(), expected.T)
        signed = np.arange(expected.shape[1]) - 11
        np.testing.assert_array_equal(actual @ signed, expected @ signed)
        compact = actual.matvec(signed, compact=True)
        np.testing.assert_array_equal(compact.expand(), expected @ signed)
        self.assertEqual(compact.total(), (expected @ signed).sum())
        for i, j in [(0, 0), (1, 3), (actual.shape[0]-1, actual.shape[1]-1)]:
            self.assertEqual(actual[i, j], expected[i, j])

    def test_mixed_axes(self):
        a = Groups([0, 2, 2, 5, 8], 2)
        b = Groups([6, 2, 2, 0, 2, 1], 2)
        c = Groups([2, 7, 6, 2, 8, 7], 2)
        d = Words(2, 2)
        f, g = [2, 1, -1], [0, -2, 7]
        left, right = Matrix(a, b, f), Matrix(c, d, g)
        x, y = reference(a, b, f), reference(c, d, g)
        self.check(left @ right, x @ y)
        self.check((left @ right) @ right.T, x @ y @ y.T)
        self.check(left @ (right @ right.T), x @ y @ y.T)
        w = [1, 0, -3, 2**89, 9, -1]
        self.check(left.compose(right, weights=w), (x * w) @ y)
        z = right.matvec(list(range(16)), compact=True)
        np.testing.assert_array_equal((left @ z).expand(), x @ y @ list(range(16)))

    def test_aligned_and_weighted(self):
        a, b = Words(2, 3), Words(3, 3, "suffix")
        f, g = [2, 1, 0, 3], [-4, 0, 3, 6]
        left, right = Matrix(a, b, f), Matrix(b, a, g)
        x, y = reference(a, b, f), reference(b, a, g)
        self.check(left @ right, x @ y)
        w = np.array([2**70 + i for i in range(64)], dtype=object)
        self.check(left.compose(right, weights=w), (x * w) @ y)
        factors = np.array([[1, 2, 0, -1], [3, 1, -1, 1], [2, 0, 6, 7]])
        v = np.kron(np.kron(*factors[:2]), factors[2])
        self.check(left.compose(right, factors=factors), (x * v) @ y)
        self.check(left.compose(right, masses=b.weighted(factors)), (x * v) @ y)
        np.testing.assert_array_equal(left.apply_factors(factors).expand(), x @ v)
        self.check(Matrix(a, b) @ Matrix(b, a), reference(a, b, [0,0,0,1]) @
                   reference(b, a, [0,0,0,1]))

    def test_word_power_and_modular_composition(self):
        for m, n in [(2, 3), (2, 4), (5, 3), (5, 4)]:
            a, b = Words(n, m), Words(n, m, "suffix")
            for coeff in [[0]*m + [1], [1]*(m+1)]:
                mat = Matrix(a, b, coeff, modulus=9)
                dense = reference(a, b, coeff).astype(np.int64) % 9
                for e in [1, 2, 5]:
                    ref = np.linalg.matrix_power(dense, e) % 9
                    obj = mat**e
                    np.testing.assert_array_equal(obj.to_dense(), ref)
                    self.assertEqual(obj[1, 2], ref[1, 2])
                    self.assertEqual(obj.T[2, 1], ref[1, 2])
                    v = np.arange(a.size, dtype=np.int64)
                    np.testing.assert_array_equal(obj @ v, ref @ v % 9)
        # The oriented middle join is different from the Gram contraction.
        k = Matrix.cancellation(3, 3)
        self.assertFalse(np.array_equal((k @ k).to_dense(), (k @ k.T).to_dense()))

    def test_large_without_keys(self):
        a, b = Words(64, 9), Words(64, 9, "suffix")
        left = Matrix(a, b, [1]*10)
        right = Matrix(a, b, [3**k for k in range(10)])
        weights = [[1 + (k + i) % 4 for i in range(4)] for k in range(64)]
        with patch.object(Words, "keys", side_effect=AssertionError("expanded")):
            product = left.compose(right.T, factors=weights)
            self.assertEqual(product[35, 58],
                             104999745973642516083400241216591847355878587573287663735526549212)
            self.assertEqual(product["C"*29 + "B"*35, "ABCD"*16],
                             199998983894589330453843989598173965938397627213294507214632092823)
            self.assertEqual(product.shape, (2**128, 2**128))
            self.assertEqual(product.plan(), ("Profile", "Diagonal", "Profile"))
            with self.assertRaises(ValueError):
                product.to_dense()
            with self.assertRaisesRegex(ValueError, "residual"):
                left @ left
        for r in range(7):
            n = 243 + r
            k = Matrix.cancellation(n, 9, modulus=3)
            powered = k**(10**12)
            self.assertEqual(powered.plan(), ("SmallCore(1)",))
            self.assertEqual(powered["C"*n, "C"*n], 1)
            x = np.arange(3**9) % 3
            # Compare sparse bridge iteration with the binary shortcut.
            y = x
            for _ in range(6):
                y = (k @ k).apply_bins(y).values
            np.testing.assert_array_equal((k**7).apply_bins(x).values, y)

    def test_power_core(self):
        # A graded profile requires the full small-word operator.
        p, q = Words(246, 9), Words(246, 9, "suffix")
        graded = Matrix(p, q, [1]*10, modulus=3)
        self.assertIn("SmallCore(64)", (graded**(10**12)).plan())
        # At residue 7 the support has a persistent nontrivial middle.
        k = Matrix.cancellation(250, modulus=3)
        v = np.random.default_rng(1).integers(3, size=3**9)
        power = k**41
        self.assertEqual(power.plan(), ("WalkCore(83)",))
        for nested, exponent in [((k @ k)**1000, 2000), (power**1000, 41000),
                                 (k.T @ power.T, 42)]:
            direct = k.T if exponent == 42 else k
            np.testing.assert_array_equal(nested.apply_bins(v).values,
                                          (direct**exponent).apply_bins(v).values)
        link = (k @ k)._steps[0]
        y = v
        for _ in range(40):
            y = link.apply(y)
        np.testing.assert_array_equal(power.apply_bins(v).values, y)
        self.assertTrue(np.any(y[1:]))
        self.assertEqual(power["C"*250, "C"*250], 1)
        z = power.T.apply_bins(v).values
        self.assertEqual(v.astype(object) @ y % 3, z @ v.astype(object) % 3)
        i = int(np.flatnonzero(y[1:])[0]) + 1
        x = np.zeros(3**9, dtype=object)
        x[i] = 1
        row = power.T.apply_bins(x).values
        for j in np.flatnonzero(row)[:5]:
            self.assertEqual(power._entry(i, j), row[j])

    def test_long_pair_action(self):
        a, b = Words(31, 3), Words(31, 3, "suffix")
        k = Matrix(a, b)
        square = k @ k
        self.assertEqual(square.plan(), ("PairAction",))
        ones = np.ones(a.bins, dtype=int)
        np.testing.assert_array_equal(square.apply_bins(ones).values, b.counts())
        np.testing.assert_array_equal(square.T.apply_bins(ones).values, a.counts())
        for mod in (3, 27):
            reduced = Matrix(a, b, modulus=mod)
            v = np.arange(a.bins) ** 2
            np.testing.assert_array_equal(square.apply_bins(v).values % mod,
                                          (reduced**2).apply_bins(v).values)

    def test_inverse_and_shift(self):
        a = Groups([1, 1, 2, 4, 4, 4, 8], 2)
        b = Groups([0, 1, 5, 0, 0, 6, 7, 7], 2)
        h, k = Matrix(a, a, [1, 0.5, 3]), Matrix(a, b, [-2, 4, 5])
        inv = h.inverse(shift=2)
        ref = np.linalg.inv(np.asarray(h.to_dense(), dtype=float) + 2*np.eye(7))
        right = np.asarray(k.to_dense(), dtype=float)
        for i, j in np.ndindex(ref.shape):
            self.assertAlmostEqual(inv[i, j], ref[i, j])
        v = np.arange(7) + 2.0
        np.testing.assert_allclose(h.solve(v, shift=2), ref @ v)
        np.testing.assert_allclose((inv @ k).to_dense(), ref @ right, atol=1e-13)
        np.testing.assert_allclose((k.T @ inv).to_dense(), right.T @ ref, atol=1e-13)
        result = k.matvec(np.arange(8), compact=True)
        np.testing.assert_allclose((inv @ result).expand(), ref @ right @ np.arange(8))
        with self.assertRaises(ValueError):
            k.inverse(shift=2)

    def test_extreme_populations(self):
        a = Words(64, 1)
        k = Matrix(a, a)
        inv = k.inverse(shift=1)
        expected = 1 / (1 + a.counts()[a.key(0)])
        for op in (inv @ k, k @ inv):
            self.assertAlmostEqual(op[0, 0] / expected, 1)
        b = Groups([0, 1], 1)
        h = Matrix(b, b, [0, 1e20])
        np.testing.assert_allclose(h.solve([1, 2], shift=1), [1e-20, 2e-20], atol=0)
        large = Words(243, 12)
        with patch.object(Words, "counts", side_effect=AssertionError("allocated")):
            with self.assertRaisesRegex(ValueError, "512 MiB"):
                Matrix(large, large)**10000
        a, b = Groups([0, 0], 1), Groups([1, 1], 1)
        r = Result(b, np.array([0, 2**62, 0], dtype=np.int64))
        self.assertEqual((Matrix(a, a) @ r)[0], 2**63)
        with self.assertRaises(ValueError):
            r.values[0] = 1

    def test_errors_and_integer_bounds(self):
        a = Groups([0, 0, 1], 1)
        k = Matrix(a, a)
        self.assertEqual((k**7)[0, 1], 64)
        one = np.array([2**62, 2**62, 3], dtype=np.int64)
        self.assertEqual((k @ one)[1], 2**63)
        self.assertEqual(((k @ k) @ one)[0], 2**64)
        with self.assertRaises(ValueError):
            k @ [1, 2]
        with self.assertRaises(ValueError):
            k @ Matrix(a, a, modulus=3)
        with self.assertRaises(ValueError):
            k @ Matrix(Words(2, 1), a)
        with self.assertRaises(IndexError):
            k[-1, 0]
        with self.assertRaises(TypeError):
            Matrix(a, a, modulus=3) @ [1.0, 2.0, 3.0]
        with self.assertRaises(ValueError):
            Groups([0, 1, 3], 1)
        with self.assertRaises(ValueError):
            k.solve([1, 2, 3], shift=0)


if __name__ == "__main__":
    unittest.main()
