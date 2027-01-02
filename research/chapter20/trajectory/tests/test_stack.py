from copy import deepcopy
import unittest

import torch
from torch import nn
from torch.nn import functional as F
from wittpath.stack import ProjectionStack,discover_stack_scale,rescale_stack_


class Transposed(nn.Module):
    def __init__(self,rows,cols):
        super().__init__()
        self.weight = nn.Parameter(torch.randn(rows,cols))
        self.bias = nn.Parameter(torch.randn(cols))

    def forward(self,x):
        return x@self.weight+self.bias


class Stacks(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(58)
        self.dense = nn.Sequential(nn.Linear(7,10),nn.Tanh(),
                                   Transposed(10,5)).double().eval().requires_grad_(False)
        self.model = deepcopy(self.dense)
        self.x = torch.randn(12,7,dtype=torch.double)

    def install(self):
        return ProjectionStack(self.model,{"0":3,"2":4},transposed=["2"],train_bias=["2"])

    def test_train_through_both_and_restore(self):
        y = self.dense(self.x)
        stack = self.install()
        self.assertEqual(sum(p.numel() for p in stack.parameters()),3*17+4*15+5)
        torch.testing.assert_close(y,self.model(self.x))
        opt = torch.optim.AdamW(stack.parameters(),lr=.01)
        for _ in range(3):
            opt.zero_grad(set_to_none=True)
            self.model(self.x).square().mean().backward()
            for p in stack.parameters():
                self.assertGreater(p.grad.norm(),0.)
            opt.step()
        expected = self.model(self.x).detach()
        self.assertGreater((expected-y).norm(),.01)
        restored = stack.merge_()
        torch.testing.assert_close(expected,restored(self.x))
        self.assertIsInstance(restored[2],Transposed)
        self.assertFalse(any(p.requires_grad for p in restored.parameters()))
        with self.assertRaises(RuntimeError):
            stack.merge_()

    def test_preflight(self):
        base = self.model[0]
        with self.assertRaises(ValueError):
            ProjectionStack(self.model,{"0":3,"2":40},transposed=["2"])
        self.assertIs(base,self.model[0])
        with self.assertRaises(ValueError):
            ProjectionStack(self.model,{"0":3},train_bias=["2"])
        self.model[2].weight.requires_grad_(True)
        with self.assertRaises(ValueError):
            self.install()
        self.model.requires_grad_(False)
        self.model.add_module("alias",self.model[0])
        with self.assertRaises(ValueError):
            self.install()

    def test_prevent_bad_merge(self):
        stack = self.install()
        before = stack.original["0"].weight.clone()
        with torch.no_grad():
            self.model[0].active.up.add_(1.)
            self.model[2].active.down.fill_(float("nan"))
        with self.assertRaises(ValueError):
            stack.merge_()
        torch.testing.assert_close(stack.original["0"].weight,before)

    def test_reciprocal_scaling(self):
        self.install()
        y = self.model(self.x)
        rescale_stack_(self.model,.25)
        torch.testing.assert_close(self.model(self.x),y)
        for s in (0.,float("nan"),1e-320):
            with self.assertRaises(ValueError):
                rescale_stack_(self.model,s)
        torch.testing.assert_close(self.model(self.x),y)

    def test_trajectory_search_chooses_matching_representation(self):
        self.install()
        reference = rescale_stack_(deepcopy(self.model),2.)
        original = deepcopy(self.model.state_dict())
        def optimizer(m):
            opt = torch.optim.AdamW(m.parameters(),lr=.01)
            def step(x):
                opt.zero_grad(set_to_none=True)
                m(x).square().mean().backward()
                opt.step()
            return step
        support = self.x[:8].chunk(4)
        readout = lambda m:m(self.x[8:])
        scale,rows = discover_stack_scale(reference,self.model,support,optimizer,readout,
                                         scales=(1.,.5,2.),checkpoints=(1,4))
        self.assertEqual(scale,2.)
        self.assertLess(max(abs(x) for x in rows[-1]["kl"]),1e-12)
        torch.testing.assert_close(self.model.state_dict(),original)
        self.assertTrue(all(p.grad is None for p in self.model.parameters()))
        with self.assertRaises(ValueError):
            discover_stack_scale(reference,self.model,support,optimizer,readout,
                                 checkpoints=(1,5))

    def test_biasless_affine_subclass(self):
        class CastLinear(nn.Linear):
            def forward(self,x):
                return F.linear(x,self.weight.to(x.dtype))
        m = nn.Sequential(CastLinear(7,9,bias=False),nn.Linear(9,4,bias=False))
        m.eval().double().requires_grad_(False)
        expected = m(self.x)
        ranks = {"0":3,"1":2}
        with self.assertRaises(ValueError):
            ProjectionStack(m,ranks)
        with self.assertRaises(ValueError):
            ProjectionStack(m,ranks,linear_like=["0"],train_bias=["1"])
        stack = ProjectionStack(m,ranks,linear_like=["0"])
        self.assertEqual(sum(p.numel() for p in stack.parameters()),3*16+2*13)
        torch.testing.assert_close(expected,m(self.x))
        optimizer = torch.optim.AdamW(stack.parameters(),lr=.02)
        m(self.x).square().mean().backward()
        optimizer.step()
        changed = m(self.x).detach()
        self.assertGreater((changed-expected).norm(),0.)
        stack.merge_()
        self.assertIsNone(m[0].bias)
        torch.testing.assert_close(m(self.x),changed)
