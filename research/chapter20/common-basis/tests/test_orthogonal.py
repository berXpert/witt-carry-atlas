"""Tests of real simultaneous orthogonal reduction, including repeated copies."""
import unittest

import numpy as np

from examples.orthogonal import data, predict
from wittcommon.orthogonal import discover


def hidden(widths, count=3, repeat=False, seed=35):
    rng = np.random.default_rng(seed)
    n = sum(widths)
    q = np.linalg.qr(rng.standard_normal((n,n)))[0]
    matrices = []
    for _ in range(count):
        a = np.zeros((n,n))
        offset = 0
        for w in widths:
            if not repeat or offset == 0:
                block = rng.standard_normal((w,w))
            a[offset:offset+w,offset:offset+w] = block
            offset += w
        matrices.append(q @ a @ q.T)
    return matrices


class OrthogonalTests(unittest.TestCase):
    def test_noncommuting_and_products(self):
        mats = hidden([3,1,2,3])
        a, b, c = mats
        self.assertGreater(np.linalg.norm(a@b-b@a), 0.1)
        p = discover(iter(mats))
        self.assertEqual(p.kind, "orthogonal")
        self.assertEqual(p.widths, (1,2,3,3))
        self.assertEqual(p.slots, 9*9+3*(1+4+9+9))
        self.assertLess(max(p.residuals), 1e-10)
        self.assertFalse(p.basis.flags.writeable)
        self.assertTrue(all(not block.flags.writeable for block in p.blocks))
        np.testing.assert_allclose(p.basis.T @ p.basis, np.eye(9), atol=1e-11)
        for x in (np.arange(9), np.eye(9), np.empty((9,0)), np.eye(9)[:,::2]*1j):
            y = p.to_basis(x)
            np.testing.assert_allclose(p.from_basis(y), x, atol=1e-11)
            np.testing.assert_allclose(p.apply(1,x), b@x, atol=1e-10)
            np.testing.assert_allclose(p.from_basis(p.apply_basis(1,y)), b@x, atol=1e-10)
            expected = a @ c @ b @ x
            ids = [0,2,1]
            np.testing.assert_allclose(p.product(ids,x), expected, atol=1e-9)
            np.testing.assert_allclose(p.compose(ids) @ x, expected, atol=1e-9)
            np.testing.assert_allclose(p.from_basis(p.product_basis(ids,y)),
                                       expected, atol=1e-9)
            np.testing.assert_allclose(p.compose([]) @ x, x, atol=1e-10)
            np.testing.assert_array_equal(p.product([],x), x)

    def test_scale_and_diagonal(self):
        rng = np.random.default_rng(1)
        q = np.linalg.qr(rng.standard_normal((16,16)))[0]
        mats = [s * (q * rng.standard_normal(16)) @ q.T for s in (1e200,1e-200,0)]
        p = discover(mats)
        self.assertEqual(p.widths, (1,)*16)
        self.assertLess(max(p.residuals), 1e-10)
        self.assertEqual(p.residuals[-1], 0.0)
        self.assertEqual(discover([np.zeros((4,4))]*2).widths, (1,)*4)

    def test_identical_irreducible_copies(self):
        # A generic combination repeats its eigenvalues across identical copies.
        mats = hidden([2]*4, repeat=True)
        p = discover(mats)
        self.assertEqual(p.widths, (2,)*4)
        self.assertLess(max(p.residuals), 1e-10)
        np.testing.assert_allclose(p.apply(2, np.eye(8)), mats[2], atol=1e-10)

    def test_skew_and_random(self):
        rng = np.random.default_rng(27)
        q = np.linalg.qr(rng.standard_normal((10,10)))[0]
        j = np.array([[0,1],[-1,0]])
        skew = [q @ np.kron(np.diag(rng.standard_normal(5)),j) @ q.T for _ in range(3)]
        self.assertEqual(discover(skew).widths, (2,)*5)
        self.assertIsNone(discover(rng.standard_normal((3,16,16))))

    def test_cumulative_error_and_extension(self):
        # Many small couplings can exceed the total tolerance.
        a = np.eye(8)
        b = 2*a + 4e-7*np.ones_like(a)
        p = discover([a, a])
        self.assertIsNone(p.extend([b], tol=1e-7))
        self.assertLess(p.extend([b], tol=1e-5).residuals[-1], 1e-5)
        self.assertEqual(len(p.residuals), 2)
        self.assertIs(p.extend([]), p)

    def test_chapter_partners(self):
        partner = data()
        a = partner(1)
        p = discover([a, partner(2)])
        self.assertEqual(p.widths, (1,)*9 + (2,)*36)
        self.assertEqual(p.slots, 6867)
        units = [pow(2,t,81) for t in range(54)]
        full = p.extend(partner(k) for k in units[2:])
        self.assertIs(full.basis, p.basis)
        self.assertEqual(full.slots, 14823)
        self.assertIsNone(p.extend([partner(3)]))
        self.assertLess(max(full.residuals), 1e-10)
        cutoff = len(a)*np.finfo(float).eps*np.linalg.norm(a)
        for t, predicted in enumerate(predict(p, len(units), cutoff)):
            for x, group in zip(predicted, full.blocks):
                np.testing.assert_allclose(x,group[t],atol=1e-9)

    def test_no_silent_misuse(self):
        a = np.eye(5)
        for bad in ([a], [a, np.eye(3)], [a, a[:3]], [a, a*np.nan],
                    [a, np.full((5,5), 2**63, dtype=np.uint64)]):
            with self.assertRaises(ValueError):
                discover(bad)
        with self.assertRaises(TypeError):
            discover([a, a*1j])
        self.assertIsNone(discover([np.eye(1)]*2))
        p = discover([a, a])
        for bad in (-1,2):
            with self.assertRaises(IndexError):
                p.compose([bad])
        with self.assertRaises(TypeError):
            p @ a
        with self.assertRaises(ValueError):
            p.apply(0,np.ones(3))
        for tol in (np.nan, -1., 1.):
            with self.assertRaises(ValueError):
                discover([a, a], tol=tol)
            with self.assertRaises(ValueError):
                p.extend([a], tol=tol)


if __name__ == "__main__":
    unittest.main()
