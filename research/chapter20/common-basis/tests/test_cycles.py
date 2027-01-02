"""Optional integration using the previous Fourier backend."""
from pathlib import Path
import unittest

import numpy as np

from examples.cycles import hidden
from wittcommon.cycles import discover

try:
    import wittbasis
except ModuleNotFoundError as e:
    if e.name != "wittbasis":
        raise
    wittbasis = None


@unittest.skipUnless(wittbasis, "optional wittbasis backend absent")
class CycleTests(unittest.TestCase):
    def test_ambiguous_individuals(self):
        for n in (31, 47, 81, 127, 243, 257, 509, 1021):
            for sign in (1, -1):
                matrices = hidden(n, sign=sign)
                for a in matrices:
                    self.assertIsNone(wittbasis.discover(a))
                plan = discover(matrices)
                self.assertTrue(plan.label.startswith("joint"))
                self.assertEqual(plan.signs, (sign, sign, -sign))
                self.assertEqual(plan.widths, (1,)*n)
                self.assertEqual(plan.slots, 3*n)
                x = np.random.default_rng(58).standard_normal(n)
                a, b, c = matrices
                y = a @ (c @ (b @ x))
                np.testing.assert_allclose(plan.product((0,2,1), x), y, atol=1e-12)
                np.testing.assert_allclose(plan.compose((0,2,1)) @ x, y, atol=1e-12)
                self.assertGreater(np.max(np.abs(y-c @ (a @ (b @ x)))), 1e-3)

    def test_chapter(self):
        path = Path(__file__).resolve().parents[2] / "data"
        a = np.loadtxt(path/"81.csv", delimiter=",")
        b = a[5*np.arange(81) % 81]
        c = a @ b.T
        self.assertEqual(np.max(np.abs(a @ b - b @ a)), 24)
        plan = discover([a,b,c])
        self.assertEqual(plan.signs, (-1, -1, 1))
        self.assertEqual(plan.slots, 3*161)
        self.assertEqual(max(plan.widths), 5)
        np.testing.assert_array_equal(plan.permutation, 2*np.arange(81) % 81)
        for i, m in enumerate((a,b,c)):
            self.assertIs(plan.members[i].layout, plan.members[0].layout)
            np.testing.assert_allclose(plan.members[i].to_dense(), m, atol=1e-11)
        rng = np.random.default_rng(41)
        x = rng.normal(size=(81,4)) + 1j*rng.normal(size=(81,4))
        np.testing.assert_allclose(plan.apply(1, x), b @ x, atol=1e-12)
        np.testing.assert_allclose(plan.product((0,2,1), x), a @ (c @ (b @ x)), atol=1e-8)
        np.testing.assert_allclose(plan.compose([0,2,1]).to_dense(), a @ c @ b, atol=1e-8)
        np.testing.assert_allclose(plan.product((), x), x, atol=1e-12)
        np.testing.assert_allclose(plan.compose(()) @ x, x, atol=1e-12)
        ordinary = np.loadtxt(path/"7000.csv", delimiter=",")
        self.assertIsNone(discover([a, ordinary]))

    def test_refusal(self):
        a, b, c = hidden(127)
        self.assertIsNotNone(discover([a,b]))
        # A single entry away from the first row and the pilot rows.
        c[32,58] = np.nextafter(c[32,58], np.inf)
        self.assertIsNone(discover([a,b,c]))
        self.assertIsNone(discover([a,b,hidden(127, seed=47)[2]]))
        for matrices in ([a], [a,b[:10]], [a,a*1j], [a,a+np.nan],
                         [a,np.full(a.shape,2**53+1)]):
            with self.assertRaises((TypeError,ValueError)):
                discover(matrices)
        with self.assertRaises(IndexError):
            discover([a,b]).compose([0,-1])

    def test_undirected_and_single_proposals(self):
        n = 127
        p = np.random.default_rng(91).permutation(n)
        d = (p[:,None] - p) % n
        ids = np.minimum(d, n-d)
        q = discover([ids % 8, ids % 9])
        self.assertEqual(q.label, "joint undirected cycle")
        # One distinctive matrix can supply a generator for the entire family.
        s = (p[:,None] + p) % n
        q = discover([d, s % 5])
        self.assertEqual(q.signs, (1,-1))
        self.assertEqual(q.slots, 2*n)


if __name__ == "__main__":
    unittest.main()
