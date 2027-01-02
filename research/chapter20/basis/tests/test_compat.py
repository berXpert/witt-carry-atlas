"""Optional end-to-end integration on the earlier library wheels."""
import unittest

import numpy as np

from examples.chapter import partner
from wittbasis import discover

try:
    import wittdiscover
    import wittmatrix
except ImportError:
    wittdiscover = wittmatrix = None


@unittest.skipUnless(wittdiscover and wittmatrix, "optional previous packages absent")
class CompatibilityTests(unittest.TestCase):
    def test_arithmetic(self):
        a = partner(81).astype(int)
        r = wittdiscover.discover(a, seed=35)
        p, g = discover(r.model), discover(r.model @ r.model.T)
        np.testing.assert_allclose(p.to_dense(), a, atol=1e-12)
        np.testing.assert_allclose(g.to_dense(), a @ a.T, atol=1e-11)
        np.testing.assert_allclose(g.data, (p @ p.T).data, atol=1e-11)
        sampled = wittdiscover.discover(a, seed=35, verify="sample")
        self.assertEqual(discover(sampled.model).status,"sampled")

    def test_digital(self):
        score = (2, -8, 4, 9, 1)
        def entry(i,j):
            for k,p in enumerate([1,3,2,0]):
                if i//3**p % 3 != j//3**p % 3:
                    return score[k]
            return score[-1]
        src = wittdiscover.discover(entry,81,seed=35).model
        plan = discover(src)
        x = list(range(81))
        np.testing.assert_array_equal((plan@plan)@x, (src@src)@x)

    def test_hierarchy(self):
        h = wittmatrix.Hierarchy([1]*101)
        c = discover(h)
        self.assertEqual(c.shape, h.shape)
        self.assertEqual((c@c)[0,0], (h@h)[0,0])
        self.assertEqual((c**-1)[32,58], h.inverse()[32,58])
        self.assertEqual((c**5)[32,58], (h**5)[32,58])
        with self.assertRaises(ValueError):
            discover(wittmatrix.Hierarchy([1,2,3],modulus=3))
        self.assertIsNone(discover(wittmatrix.Matrix.cancellation(250,modulus=3)))
