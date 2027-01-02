"""Small dense references assembled independently of every tree implementation."""
import unittest

import numpy as np
import torch

from wittprobe import blind_symmetric, fit_products, reveal


class Dense:
    def __init__(self,n=128,leaf=8,symmetric=False,cap=1):
        rng = np.random.default_rng(550)
        a = np.zeros((n,n))
        for j in range(0,n,leaf):
            tile = rng.normal(size=(leaf,leaf))
            a[j:j+leaf,j:j+leaf] = tile+tile.T if symmetric else tile
        self.ranks = {}
        size = n//2
        while size>=leaf:
            h = n//size
            ranks = (np.arange(h//2)%cap+1).repeat(2)
            for j in range(0,h,2):
                i = slice(j*size,(j+1)*size)
                k = slice((j+1)*size,(j+2)*size)
                r = ranks[j]
                a[i,k] = rng.normal(size=(size,r))@rng.normal(size=(r,size))
                a[k,i] = a[i,k].T if symmetric else rng.normal(size=(size,r))@rng.normal(size=(r,size))
            self.ranks[h] = ranks
            size //= 2
        self.labels = rng.permutation(n)
        self.a = torch.from_numpy(a[self.labels][:,self.labels])
        self.count = self.back = 0

    def __call__(self,x):
        self.count += len(x)
        return x@self.a.T

    def adjoint(self,x):
        self.back += len(x)
        return x@self.a


class ProductTests(unittest.TestCase):
    def check_matrix(self,op,model):
        x = torch.eye(len(op.a),dtype=torch.float64)
        torch.testing.assert_close(model(x),op.a.T,rtol=1e-8,atol=1e-8)
        model(x).sum().backward()
        self.assertTrue(all(p.grad is not None for p in model.parameters()))

    def test_forward_only_and_plan_reuse(self):
        op = Dense()
        plan = reveal(op,128)
        self.assertEqual(plan.leaf,8)
        self.assertEqual(plan.probes,op.count)
        for h in op.ranks:
            labels = op.labels[plan.order].reshape(h,-1)//(128//h)
            self.assertTrue((labels==labels[:,:1]).all())
        model,report = fit_products(op,128,plan=plan,batch=7,dtype=torch.float64)
        self.assertEqual(report.fit_forward,64)
        self.assertEqual(report.forward,op.count)
        self.assertEqual(report.fit_adjoint,0)
        self.check_matrix(op,model)
        before = op.count
        other,second = fit_products(op,128,plan=plan,adjoint=op.adjoint,dtype=torch.float64)
        self.assertEqual(second.fit_adjoint,8+4+8)
        self.assertEqual(op.back,second.fit_adjoint)
        self.assertEqual(op.count-before,second.validation)
        self.check_matrix(op,other)

    def test_single_split(self):
        op = Dense(n=16)
        model,report = fit_products(op,16,leaf=8,batch=3,dtype=torch.float64)
        self.assertEqual(report.fit_forward,16)
        self.check_matrix(op,model)

    def test_symmetric(self):
        op = Dense(symmetric=True)
        model,report = fit_products(op,128,symmetric=True,extra=3,dtype=torch.float64)
        self.assertEqual(report.fit_forward,8+4+3)
        self.assertEqual(report.forward,op.count)
        self.check_matrix(op,model)

    def test_packed_symmetric_preserves_symmetry_after_update(self):
        op = Dense(symmetric=True)
        m,report = fit_products(op,128,symmetric=True,tie=True,dtype=torch.float64)
        self.assertEqual(report.forward,op.count)
        self.assertEqual(sum(p.numel() for p in m.parameters()),16*36+4*128)
        self.check_matrix(op,m)
        with torch.no_grad():
            for p in m.parameters():
                p.add_(.01*torch.randn_like(p))
        x = torch.eye(128,dtype=torch.float64).view(4,32,128)
        a = m(x).reshape(128,128)
        torch.testing.assert_close(a,a.T)
        with self.assertRaises(ValueError):
            fit_products(op,128,tie=True)

    def test_false_symmetry_and_wrong_adjoint(self):
        op = Dense()
        for options in [dict(symmetric=True),dict(adjoint=op)]:
            with self.assertRaisesRegex(ValueError,"held-out"):
                fit_products(op,128,**options)

    def test_reject_unknown_structure_or_bad_callbacks(self):
        a = torch.randn(32,32,generator=torch.Generator().manual_seed(35),dtype=torch.float64)
        with self.assertRaises(ValueError):
            reveal(lambda x:x@a,32)
        with self.assertRaises(ValueError):
            reveal(lambda x:x[:,1:],32)
        with self.assertRaises(TypeError):
            reveal(lambda x:x.float(),32)
        with self.assertRaises(ValueError):
            reveal(lambda x:x*float("nan"),32)

    def test_hidden_mixed_ranks(self):
        op = Dense(symmetric=True,cap=4)
        model,report = blind_symmetric(op,128,dtype=torch.float64)
        self.assertEqual(report.forward,op.count)
        self.assertEqual(report.fit_adjoint,0)
        for h,ranks in op.ranks.items():
            groups = op.labels[model.order.numpy()].reshape(h,-1)//(128//h)
            self.assertTrue((groups==groups[:,:1]).all())
            np.testing.assert_array_equal(model.inferred[h],ranks[groups[:,0]])
        self.check_matrix(op,model.compact())

    def test_blind_reject_wrong_cap_or_asymmetry(self):
        for op in [Dense(symmetric=True,cap=3),Dense()]:
            with self.assertRaises(ValueError):
                blind_symmetric(op,128,max_rank=1,trials=8)


if __name__=="__main__":
    unittest.main()
