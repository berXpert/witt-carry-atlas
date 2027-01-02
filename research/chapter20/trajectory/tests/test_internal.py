"""Check trainable affine residuals without requiring actual model weights."""
import unittest

import torch
from torch.nn import functional as F
from wittmove import PairwiseBasis
from wittpath.internal import InternalAdapter


class InternalAdapterTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(104)
        self.m = InternalAdapter(16,8,4,gain=3.75,dtype=torch.float64)
        self.x = torch.randn(3,5,16,dtype=torch.float64)
        self.skip = torch.randn(3,5,8,dtype=torch.float64)
        self.w = torch.randn(8,16,dtype=torch.float64)

    def test_init_and_fold_after_training(self):
        bias = torch.randn(8,dtype=torch.float64)
        original = self.w.clone()
        target = torch.randn_like(self.skip)
        base = self.skip+F.linear(self.x,self.w,bias)
        torch.testing.assert_close(self.m(self.x,base),base,rtol=0,atol=0)
        opt = torch.optim.AdamW(self.m.parameters(),lr=.01)
        ctrl = PairwiseBasis(self.m,opt,interval=2,cutoff=0.)
        for i in range(6):
            opt.zero_grad(set_to_none=True)
            F.mse_loss(self.m(self.x,base),target).backward()
            ctrl.observe()
            opt.step()
            before = self.m(self.x,base)
            ctrl.update()
            torch.testing.assert_close(self.m(self.x,base),before)
        self.assertGreater(float((before-base).detach().norm()),.01)
        for b in (bias,None):
            w,c = self.m.fold(self.w,b)
            actual = self.skip+F.linear(self.x,w,c)
            ref = self.m(self.x,self.skip+F.linear(self.x,self.w,b))
            torch.testing.assert_close(actual,ref)
        torch.testing.assert_close(self.w,original)

    def test_gradient_through_normalized_frozen_head(self):
        x = self.x.detach().requires_grad_()
        w = torch.randn(34,8,dtype=torch.float64)
        target = torch.randint(34,(15,))
        with torch.no_grad():
            self.m.active.up.normal_()
        def loss(z):
            return F.cross_entropy(F.linear(F.rms_norm(z,(8,),eps=1e-6),w).reshape(15,34),target)
        params = (x,*self.m.parameters())
        actual = torch.autograd.grad(loss(self.m(x,self.skip+F.linear(x,self.w))),params)
        ref = self.w+self.m.gain*self.m.active.up@self.m.active.down
        expected = torch.autograd.grad(loss(self.skip+F.linear(x,ref,self.m.gain*self.m.active.bias)),params)
        torch.testing.assert_close(actual,expected)

    def test_invalid(self):
        for args in ((16,8,9),(16,8,0),(0,8,4)):
            with self.assertRaises(ValueError):
                InternalAdapter(*args)
        with self.assertRaises(ValueError):
            self.m(self.x,self.skip[0])
        with self.assertRaises(ValueError):
            self.m.fold(self.w.T)
        with self.assertRaises(ValueError):
            InternalAdapter(16,8,2,gain=float("nan"))
