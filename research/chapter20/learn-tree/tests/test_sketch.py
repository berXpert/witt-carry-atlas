"""Independent dense and oracle checks for the selected-entry solver."""
import unittest
from unittest.mock import patch

import numpy as np
import torch
from witttree import TreeProjection

from witthier.sketch import OrderedTree, discover_axes, discover_order, discover_partition, fit_entries


def planted(d, leaf, seed):
    # Generate each rectangle independently, with distinct left/right factors.
    rng = np.random.default_rng(seed)
    w = np.empty((d,d))
    for i in range(0,d,leaf):
        w[i:i+leaf, i:i+leaf] = rng.normal(size=(leaf,leaf))
    b = leaf
    while b < d:
        for j in range(d//b):
            r, c = b*j, b*(j^1)
            w[r:r+b, c:c+b] = np.outer(rng.normal(size=b), rng.normal(size=b))
        b *= 2
    labels = rng.permutation(d)
    return w[np.ix_(labels,labels)], labels


class SketchTests(unittest.TestCase):
    def test_blind_splits_and_products(self):
        for d, leaf, seed in ((4,2,23), (30*2,15,2), (128,8,35), (144,9,81)):
            w, labels = planted(d,leaf,seed)
            seen = np.zeros((d,d),dtype=bool)
            requests = []
            def query(i,j):
                seen[i,j] = True
                requests.append(w[i,j].size)
                return w[i,j]
            state = torch.random.get_rng_state()
            with patch.object(TreeProjection,"matrix",side_effect=AssertionError):
                fitted = fit_entries(query,d,leaf,rtol=1e-11,dtype=torch.float64)
                self.assertTrue(torch.equal(state,torch.random.get_rng_state()))
                order = fitted.order.numpy()
                b = leaf
                while b<d:
                    ids = labels[order].reshape(-1,b)//b
                    self.assertTrue((ids == ids[:, :1]).all())
                    b *= 2
                y = fitted(torch.eye(d,dtype=torch.float64)).detach().T.numpy()
                np.testing.assert_allclose(y,w,rtol=1e-12,atol=1e-12)
                if d>=128:
                    self.assertLess(seen.sum(),d*d/2)
                    np.testing.assert_allclose(y[~seen],w[~seen],rtol=1e-12,atol=1e-12)
                self.assertEqual(sum(requests),d*(leaf+8*((d//leaf).bit_length()-1)))

    def test_explicit_order_and_autograd(self):
        w, labels = planted(48,6,58)
        order = np.argsort(labels)
        model = fit_entries(lambda i,j:w[i,j],48,6,order=order,dtype=torch.float64)
        x = torch.randn(3,2,48,dtype=torch.float64).transpose(0,1).requires_grad_()
        ref = torch.from_numpy(w)
        expected = x @ ref.T
        y = model(x)
        torch.testing.assert_close(y,expected)
        grad = torch.randn_like(y)
        y.backward(grad)
        torch.testing.assert_close(x.grad,grad @ ref)
        self.assertTrue(all(p.grad is not None for p in model.parameters()))
        self.assertEqual(tuple(model(x[:0]).shape),(0,3,48))
        torch.testing.assert_close(model(x[0,0]),expected[0,0])
        cpu_copy = OrderedTree(TreeProjection(48,48,8,{2:1,4:1,8:1}).double(),
                               np.arange(48))
        cpu_copy.load_state_dict(model.state_dict())
        torch.testing.assert_close(cpu_copy(x),expected)
        with self.assertRaises(ValueError):
            model(torch.zeros(7))

    def test_wrong_order_and_noise(self):
        w,_ = planted(128,8,81)
        model = fit_entries(lambda i,j:w[i,j],128,order=np.arange(128),dtype=torch.float64)
        fitted = model(torch.eye(128,dtype=torch.float64)).detach().T.numpy()
        self.assertGreater(np.linalg.norm(fitted-w)/np.linalg.norm(w),.5)
        noise = np.random.default_rng(81).normal(size=w.shape)
        for a in (w+.001*noise,noise,np.ones_like(w),np.zeros_like(w)):
            with self.assertRaisesRegex(ValueError,"no identifiable"):
                discover_order(lambda i,j:a[i,j],128)

    def test_unknown_leaf(self):
        for d, leaf, seed in ((4,2,81),(112,7,58),(192,12,35),(512,8,35)):
            w, _ = planted(d,leaf,seed)
            def query(i,j):
                return w[i,j]
            order, inferred = discover_partition(query,d)
            self.assertEqual(inferred,leaf)
            model = fit_entries(query,d,leaf=None,dtype=torch.float64)
            np.testing.assert_array_equal(order,model.order.numpy())
            y = model(torch.eye(d,dtype=torch.float64)).detach().T.numpy()
            np.testing.assert_allclose(y,w,rtol=1e-12,atol=1e-12)
        # The left half has an extra partition. Reject inconsistent depth.
        w = np.empty((32,32))
        x = np.random.default_rng(35)
        w[:16,:16] = planted(16,8,35)[0]
        w[16:,16:] = x.normal(size=(16,16))
        w[:16,16:] = np.outer(x.normal(size=16),x.normal(size=16))
        w[16:,:16] = np.outer(x.normal(size=16),x.normal(size=16))
        with self.assertRaisesRegex(ValueError,"node.*size 16"):
            discover_partition(lambda i,j:w[i,j],32)
        with self.assertRaises(ValueError):
            discover_partition(lambda i,j:np.ones_like(i+j),32)
        with self.assertRaises(ValueError):
            discover_partition(lambda i,j:w[i,31-j],32)

    def test_independent_axes(self):
        for n,leaf in ((4,2),(48,6),(128,8),(112,7)):
            w, labels = planted(n,leaf,35)
            shuffle = np.random.default_rng(58).permutation(n)
            w = w[:,shuffle]
            def query(i,j):
                return w[i,j]
            rows, cols, detected = discover_axes(query,n)
            self.assertEqual(detected,leaf)
            internal = labels[rows]//leaf
            np.testing.assert_array_equal(internal,labels[shuffle[cols]]//leaf)
            m = fit_entries(query,n,leaf,order=rows,columns=cols,dtype=torch.float64)
            x = torch.randn(2,n,dtype=torch.float64)
            torch.testing.assert_close(m(x),x @ torch.from_numpy(w.T))
        with self.assertRaises(ValueError):
            fit_entries(None,16,columns=np.arange(16))

    def test_contract(self):
        for d,b in ((32,1),(64,64),(99,8),(48,8)):
            with self.assertRaises(ValueError):
                discover_order(None,d,b)
        for fn in (lambda i,j:0., lambda i,j:np.asarray((i+j)*1j),
                   lambda i,j:np.full(np.broadcast_shapes(i.shape,j.shape),np.nan)):
            with self.assertRaises(ValueError):
                discover_order(fn,32)
        for order in (np.arange(31),np.arange(32.)+.1,np.zeros(32,dtype=int),
                      np.arange(32)+1,-np.arange(32)):
            with self.assertRaises(ValueError):
                fit_entries(None,32,order=order)
        with self.assertRaises(ValueError):
            discover_order(None,32,rtol=1.)
        with self.assertRaises(ValueError):
            fit_entries(None,32,dtype=torch.int32)
        with self.assertRaisesRegex(ValueError,"zero pivot"):
            fit_entries(lambda i,j:np.zeros_like(i+j),32,order=np.arange(32))


if __name__ == "__main__":
    unittest.main()
