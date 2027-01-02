import unittest
import torch
from torch import nn
from wittalgebra.observe import IOProjection
from wittstep import (costs, product_cost, reassociate, fold_expensive, choose_products)


def model():
    def projection(r):
        return IOProjection(torch.randn(r,4),torch.randn(4,r),torch.randn(4),parts=2)
    return nn.Sequential(projection(4),projection(1)).double().eval()


class ProductTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(8)

    def test_cost(self):
        c = product_cost(10,4,4,4)
        self.assertEqual((c.factored,c.associated,c.folded),(320,224,160))
        with self.assertRaises(ValueError):
            product_cost(-1,1,1,1)

    def test_gradient_and_parts(self):
        m = model()
        alt = reassociate(m)
        self.assertEqual(m.state_dict().keys(),alt.state_dict().keys())
        self.assertFalse(alt[0].training)
        for n in (2,16):
            x = torch.randn(n,4,dtype=torch.double,requires_grad=True)
            for a,b in [(0,1),(1,2),(0,2)]:
                y,z = (t[0](x,a,b) for t in (m,alt))
                torch.testing.assert_close(y,z)
                old = torch.autograd.grad(y.square().sum(),(x,*m[0].parameters()))
                new = torch.autograd.grad(z.square().sum(),(x,*alt[0].parameters()))
                torch.testing.assert_close(old,new)
        with self.assertRaises(ValueError):
            alt[0](x,2,2)

    def test_fold(self):
        m = model()
        out = fold_expensive(m)
        self.assertEqual(list(costs(out,32)),["1"])
        self.assertIsNotNone(m[0].down)
        self.assertIsNone(out[0].down)
        x = torch.randn(8,4,dtype=torch.double)
        torch.testing.assert_close(m(x),out(x))
        torch.testing.assert_close(m[0](x,1,2),out[0](x,1,2))
        with self.assertRaises(ValueError):
            fold_expensive(m,names=["1"])
        self.assertNotEqual(out[1].up.data_ptr(),m[1].up.data_ptr())

    def test_guard(self):
        m = model()
        x = torch.randn(16,4,dtype=torch.double)
        before = m(x).detach()
        def advance(t,opt,b,j):
            opt.zero_grad()
            t(b).square().mean().backward()
            opt.step()
        def run(limit):
            return choose_products(m,batches=[x]*4,optimizer=lambda t:torch.optim.SGD(t.parameters(),1e-4),
                                   advance=advance,probe=lambda t:t(x),rows=16,limit=limit)
        for limit,expected in [(0.,[]),(100.,["0"])]:
            chosen,d = run(limit)
            self.assertEqual(d["chosen"],expected)
            self.assertGreater(d["trials"][0]["error"],0)
            torch.testing.assert_close(chosen(x),before)
            self.assertTrue(torch.equal(m(x),before))
            self.assertTrue(all(p.grad is None for p in m.parameters()))
        with self.assertRaises(ValueError):
            run(float("nan"))

    def test_tied_parameters(self):
        m = model()
        with self.assertRaises(ValueError):
            reassociate(nn.Sequential(m[0],m[0]))
        m[0].down.requires_grad_(False)
        with self.assertRaises(ValueError):
            fold_expensive(m)
