import unittest
from unittest.mock import patch

import torch
from torch.nn import functional as F

from witttree import TreeProjection,levels


class ProjectionTest(unittest.TestCase):
    def test_matrix_and_autograd(self):
        torch.manual_seed(35)
        for i,o,g,parts in [(16,32,4,1),(32,16,8,3)]:
            p = TreeProjection(i,o,g,{1:5,2:3,g:2},parts=parts,bias=True).double()
            with torch.no_grad():
                for e in p.edges.values():
                    e.up.normal_()
                p.bias.uniform_()
            count = parts*o*(i//g+1)+(parts*o+i)*10
            self.assertEqual(sum(v.numel() for v in p.parameters()),count)
            for start,end in [(0,parts),(0,1),(parts-1,parts)]:
                x = torch.randn(7,2,i,dtype=torch.float64).transpose(0,1).requires_grad_()
                sl = slice(start*o,end*o)
                expected = F.linear(x,p.matrix()[sl],p.bias[sl])
                with patch.object(p,"matrix",side_effect=AssertionError):
                    actual = p(x,start,end)
                    self.assertEqual(p(x[:0],start,end).shape,(0,7,(end-start)*o))
                torch.testing.assert_close(expected,actual)
                params = (x,*p.parameters())
                v = torch.randn_like(expected)
                for a,b in zip(torch.autograd.grad(expected,params,v),
                               torch.autograd.grad(actual,params,v)):
                    torch.testing.assert_close(a,b)

    def test_sibling_support(self):
        for h in levels(8):
            p = TreeProjection(16,8,8,{h:1})
            with torch.no_grad():
                p.blocks.zero_()
                e = p.edges[str(h)]
                e.down.fill_(1)
                e.up.fill_(1)
            x = torch.eye(16)
            mask = ((torch.arange(16)[:,None]//(16//h))^1)==torch.arange(8)//(8//h)
            torch.testing.assert_close(p(x),mask.float())

    def test_contract(self):
        for g,r in [(3,{}),(16,{}),(2,{2:5}),(4,{3:1}),(4,{4:-1})]:
            with self.assertRaises(ValueError):
                TreeProjection(8,8,g,r)
        p = TreeProjection(8,8,4,{2:0})
        self.assertEqual(p.ranks,{})
        for x in [torch.zeros(7),torch.tensor(0.)]:
            with self.assertRaises(ValueError):
                p(x)
        with self.assertRaises(ValueError):
            p(torch.ones(8),0,2)
