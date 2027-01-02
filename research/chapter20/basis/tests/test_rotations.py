"""Small dense oracles for learned real tensor eigenbases."""
from functools import reduce
import unittest

import numpy as np

from wittbasis.rotations import fit


def hidden(b, m, seed):
    rng = np.random.default_rng(seed)
    factors = [np.linalg.qr(rng.standard_normal((b,b)))[0] for _ in range(m)]
    q = reduce(np.kron, factors)
    # An unconstrained diagonal does not usually factor as a tensor product.
    d = rng.standard_normal((2, b**m))
    return (q*d[0]) @ q.T, (q*d[1]) @ q.T


class RotationTests(unittest.TestCase):
    def test_blind_fit_and_products(self):
        for b,m in [(2,2), (2,5), (3,2), (3,4)]:
            with self.subTest(radix=b, depth=m):
                n = b**m
                a,c = hidden(b,m,35)
                p,r = fit(a), fit(c)
                self.assertEqual(p.shape, (n,n))
                self.assertEqual(p.slots, n + m*b*b)
                self.assertEqual(p.kind, "rotations")
                self.assertIs(p.T, p)
                self.assertLess(p.residual, 1e-12)
                self.assertFalse(p.diagonal.flags.writeable)
                self.assertTrue(all(not u.flags.writeable for u in p.basis))
                self.assertEqual(len(p.basis), m)
                v = np.random.default_rng(58).standard_normal((n,3))
                for x in (v, v[:,1]):
                    np.testing.assert_allclose(p @ x, a @ x, atol=1e-12)
                    np.testing.assert_allclose(p.from_basis(p.to_basis(x)), x, atol=1e-12)
                    np.testing.assert_allclose((p @ r) @ x, a @ (c @ x), atol=1e-12)
                for i,j in [(0,0),(0,n-1),(n//2,1)]:
                    self.assertAlmostEqual(p[i,j], a[i,j])
                    self.assertAlmostEqual((r @ p)[i,j], (c @ a)[i,j])
                for e in (0,1,4):
                    np.testing.assert_allclose((p**e) @ np.eye(n),
                                               np.linalg.matrix_power(a,e), atol=1e-12)
                self.assertIsNone((p @ r).residual)

    def test_ternary_tie_and_inactive_sites(self):
        # The strongest first-site slice cannot distinguish directions 0 and
        # 1. A second slice determines the required rotation in their plane.
        a = np.kron(np.diag([20,20,-10]), np.diag([1,0,0]))
        a += np.kron([[0,3,0],[3,0,0],[0,0,0]], np.diag([0,1,0]))
        p = fit(a)
        np.testing.assert_allclose(p @ np.eye(9), a, atol=1e-13)
        for b,m in [(2,3), (3,3)]:
            n = b**m
            x,_ = hidden(b, m-1, 35)
            y,_ = hidden(b, m-1, 58)
            # Products with an arbitrary matrix generally fail. Here use
            # independent active sites whose remaining directions are scalar.
            u = x[:b,:b]
            v = y[:b,:b]
            f = np.kron(u, np.eye(n//b))
            g = np.kron(np.eye(n//b), v)
            left, right = fit(f), fit(g)
            np.testing.assert_allclose((left @ right) @ np.eye(n), f @ g, atol=1e-12)
            np.testing.assert_allclose((right @ left) @ np.eye(n), g @ f, atol=1e-12)

    def test_zero_partial_traces(self):
        # All single-site marginal traces vanish. Off-diagonal slices retain
        # the information needed to learn the basis.
        x = np.array([[0,1],[1,0]])
        a = reduce(np.kron, [x]*5)
        p = fit(a)
        np.testing.assert_allclose(p @ np.eye(32), a, atol=1e-13)
        zero = fit(np.zeros_like(a))
        self.assertEqual(zero.residual, 0)
        np.testing.assert_array_equal((zero @ p) @ np.ones(32), np.zeros(32))

    def test_residual_and_scale(self):
        a,_ = hidden(2,4,35)
        for scale in (1e-250, 1.0, 1e250):
            p = fit(a*scale)
            np.testing.assert_allclose((p @ np.eye(16))/scale, a, atol=1e-12)
        a[0,1] += 1e-6
        a[1,0] += 1e-6
        self.assertIsNone(fit(a))
        approx = fit(a, tol=1e-4)
        true = np.linalg.norm(approx @ np.eye(16) - a) / np.linalg.norm(a)
        self.assertAlmostEqual(approx.residual, true, delta=1e-14)
        self.assertGreater(true, 1e-10)

    def test_incompatible_and_invalid(self):
        a,_ = hidden(2,4,35)
        c,_ = hidden(2,4,58)
        p,r = fit(a),fit(c)
        with self.assertRaises(ValueError):
            p @ r
        rng = np.random.default_rng(7)
        for n in [4,9,16,27]:
            z = rng.standard_normal((n,n))
            self.assertIsNone(fit(z))
            self.assertIsNone(fit(z+z.T))
        for n in (0,1,2,3,6,25):
            self.assertIsNone(fit(np.eye(n)))
        self.assertIsNone(fit(np.ones((4,2))))
        with self.assertRaises(TypeError):
            fit(a.astype(complex))
        with self.assertRaises(ValueError):
            fit(a, tol=-1)
        with self.assertRaises(ValueError):
            fit([[0,np.inf],[0,0]])
        with self.assertRaises(ValueError):
            p @ np.ones(3)
        with self.assertRaises(ValueError):
            p ** -1
        with self.assertRaises(IndexError):
            p[0,16]


if __name__ == "__main__":
    unittest.main()
