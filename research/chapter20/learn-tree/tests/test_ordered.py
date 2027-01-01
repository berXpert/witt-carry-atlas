import unittest
from unittest.mock import patch

import torch
from torch.nn import functional as F
from witttree import TreeProjection,TreeSVD

from witthier import Hierarchy,discover,fit_ordered,regroup
from witthier.search import topologies


class SearchTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(35)
        torch.set_num_threads(1)

    def test_planted_independent_qkv_groups(self):
        with torch.no_grad():
            tree = TreeProjection(128,96,8,{2:2,4:1,8:1},parts=3).double()
            tree.blocks.normal_()
            for h,edge in tree.edges.items():
                edge.down.normal_()
                edge.up.normal_(std=.04/edge.down.size(1)**.5)
            hidden = Hierarchy(tuple(torch.randperm(96).tolist()),tuple(torch.randperm(128).tolist()),8)
            w = hidden.reorder(tree.matrix())
            op = fit_ordered(w,8,4,parts=3,seed=1035)
            self.assertEqual(op.ranks,tree.ranks)
            torch.testing.assert_close(op.matrix(),w,rtol=1e-10,atol=1e-10)

    def test_support_and_gradients(self):
        for parts in (1,3):
            w = torch.randn(parts*24,16,dtype=torch.float64)
            b = torch.randn(parts*24,dtype=torch.float64)
            order = discover(w,4,4,parts=parts)
            p = fit_ordered(w,4,4,parts=parts,bias=b,plan=order)
            self.assertEqual(p.hierarchy,order)
            x = torch.randn(3,2,16,dtype=w.dtype).transpose(0,1).requires_grad_()
            for start,end in ((0,parts),(parts-1,parts)):
                sl = slice(start*24,end*24)
                expected = F.linear(x,p.matrix()[sl],p.bias[sl])
                with patch.object(p.tree,"matrix",side_effect=AssertionError):
                    actual = p(x,start,end)
                    self.assertEqual(p(x[:0],start,end).shape,actual[:0].shape)
                torch.testing.assert_close(expected,actual)
                vector = torch.randn_like(actual)
                inputs = (x,*p.parameters())
                for a,c in zip(torch.autograd.grad(expected,inputs,vector),
                               torch.autograd.grad(actual,inputs,vector)):
                    torch.testing.assert_close(a,c)

    def test_regroup_exhaustive(self):
        for g,count in ((2,1),(4,3),(8,315)):
            w = torch.randn(24,16,dtype=torch.float64)
            plan = Hierarchy.identity(16,24,g)
            orders = list(topologies(plan))
            self.assertEqual(len(set(orders)),count)
            def loss(order):
                return TreeSVD(order.reorder(w),g).relative_error(4)
            chosen = regroup(w,plan,4)
            self.assertAlmostEqual(loss(chosen),min(map(loss,orders)),places=12)

    def test_global_factor_qkv(self):
        # A global rank-2 matrix must fit all three parts in native order.
        x = torch.randn(18,2,dtype=torch.float64)@torch.randn(2,12,dtype=torch.float64)
        p = fit_ordered(x,2,6,parts=3,covariance=torch.eye(12),global_factor=True)
        torch.testing.assert_close(p.matrix(),x,rtol=1e-10,atol=1e-10)
        z = torch.randn(5,12,dtype=torch.float64)
        torch.testing.assert_close(p(z,1,3),F.linear(z,x[6:]))

    def test_contract(self):
        invalid = [torch.empty(0,2),torch.ones(3,4),torch.full((8,8),float("inf"))]
        for w in invalid:
            with self.assertRaises(ValueError):
                discover(w,2,2)
        with self.assertRaises(ValueError):
            Hierarchy((0,0),(0,1),2)
        with self.assertRaises(ValueError):
            regroup(torch.randn(16,16),Hierarchy.identity(16,16,16),4)
        with self.assertRaises(ValueError):
            discover(torch.randn(8,8),4,-1)
        w = torch.randn(16,16)
        self.assertEqual(discover(w,4,2),discover(w,4,2))
