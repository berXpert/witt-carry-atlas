"""Controls for joint slice discovery and the public dispatcher."""
import unittest
import numpy as np

import wittcommon as wc
from examples.orthogonal import data


def repeated():
    rng = np.random.default_rng(35)
    q = np.linalg.qr(rng.normal(size=(4,4)))[0]
    blocks = rng.normal(size=(4,5,5))

    def build(ids):
        return np.einsum("ij,jrs,kj->irks",q,blocks[ids],q).reshape(20,20)

    return build([0,0,1,1]),build([2,3,2,3]),q


class LocalTests(unittest.TestCase):
    def test_joint_repetitions(self):
        a,b,q = repeated()
        self.assertGreater(np.linalg.norm(a@b-b@a),1.)
        p = wc.discover(iter((a,b)))
        self.assertEqual(p.kind,"local")
        self.assertEqual(p.widths,(5,5,5,5))
        self.assertEqual(p.slots,216)
        self.assertFalse(p.q.flags.writeable or p.blocks.flags.writeable)
        # Neither matrix resolves the whole orientation. Jointly, up to signs
        # and a permutation, the independently generated basis is recovered.
        np.testing.assert_allclose(np.abs(q.T@p.q).max(axis=0),1.,atol=1e-11)
        for x in (np.arange(20),np.eye(20)[:,::3]*1j,np.empty((20,0))):
            np.testing.assert_allclose(p.apply(1,x),b@x,atol=1e-10)
            np.testing.assert_allclose(p.from_basis(p.apply_basis(0,p.to_basis(x))),a@x,atol=1e-10)
            np.testing.assert_allclose(p.product([1,0],x),b@a@x,atol=1e-10)
            np.testing.assert_allclose(p.compose([1,0]) @ x,b@a@x,atol=1e-10)
            np.testing.assert_allclose(p.compose([]) @ x,x,atol=1e-10)

    def test_bounds_and_perturbation(self):
        a,b,_ = repeated()
        b[0,-1] += 1e-6
        low = wc.local.lower_bounds([a,b])
        self.assertGreater(low[4][1],1e-9)
        self.assertIsNone(wc.local.discover([a,b]))
        p = wc.local.discover([a,b],tol=1e-5)
        self.assertEqual(len(p.q),4)
        err = np.linalg.norm(p.compose([1]).to_dense()-b)/np.linalg.norm(b)
        self.assertGreaterEqual(err,low[4][1])
        self.assertAlmostEqual(err,p.residuals[1],places=13)
        self.assertIsNone(wc.discover(np.random.default_rng(1).normal(size=(3,20,20))))

    def test_scales_and_limits(self):
        a,b,_ = repeated()
        p = wc.discover([a*1e-200,b*1e200,np.zeros_like(a)],method="local")
        self.assertEqual(p.widths,(5,)*4)
        self.assertLess(max(p.residuals),1e-10)
        self.assertIsNone(wc.local.discover([a,b],block_multiple=7))
        for bad in ([a], [a,b[:,1:]], [a,b+np.inf], [a,b*1j]):
            with self.assertRaises(ValueError):
                wc.discover(bad)
        for i in (-1,3):
            with self.assertRaises(IndexError):
                p.compose([i])
        with self.assertRaises(ValueError):
            wc.discover([a,b],method="wrong")

    def test_unit_prediction_interface(self):
        partner = data()
        p = wc.discover([partner(1),partner(2)],method="orthogonal")
        for t,m in enumerate(p.unit_sequence(54)):
            np.testing.assert_allclose(m @ np.eye(81),partner(pow(2,t,81)),atol=1e-10)
        with self.assertRaises(ValueError):
            list(p.unit_sequence(-1))
