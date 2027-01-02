"""Tests for native integer forward passes during FP32 optimization."""
from copy import deepcopy
import unittest

import torch
from torch import nn
from wittalgebra.observe import IOProjection
from wittstep.native import NativeProjection
from wittdyn.precision import integer_forward,integer_training


def layer():
    return IOProjection(torch.randn(9,11),torch.randn(11,9),torch.randn(11))


class IntegerTraining(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(382)

    def test_primal_and_surrogate(self):
        m = layer()
        for bits in (4,8):
            for hidden in (4,8):
                z = torch.randn(2,11,13).transpose(1,2).requires_grad_()
                g = torch.randn_like(z)
                inputs = (z,*m.parameters())
                q = integer_forward(m,z,weight_bits=bits,hidden_bits=hidden)
                with torch.no_grad():
                    ref = NativeProjection(m,weight_bits=bits,hidden_bits=hidden)(z)
                self.assertTrue(torch.equal(q,ref))
                self.assertFalse(torch.equal(q,m(z)))
                # Hold the incoming adjoint fixed when comparing local Jacobians.
                for a,b in zip(torch.autograd.grad(q,inputs,g),torch.autograd.grad(m(z),inputs,g)):
                    torch.testing.assert_close(a,b)

    def test_ownership_repacking(self):
        m = nn.Sequential(layer(),layer())
        x = torch.randn(3,11)
        params = tuple(map(id,m.parameters()))
        opt = torch.optim.AdamW(m.parameters(),lr=.1)
        with integer_training(m,select=lambda k,p:k=="0") as names:
            self.assertEqual(names,("0",))
            y = m(x)
            with torch.no_grad():
                self.assertTrue(torch.equal(y,m[1](NativeProjection(m[0])(x))))
            y.square().mean().backward()
            self.assertTrue(all(p.grad is not None for p in m.parameters()))
            opt.step()
            with torch.no_grad():
                self.assertFalse(torch.equal(y,m(x)))
                self.assertTrue(torch.equal(m(x),m[1](NativeProjection(m[0])(x))))
            self.assertTrue(all(a.dtype==torch.float32 for row in opt.state.values()
                                for a in row.values()))
        self.assertEqual(params,tuple(map(id,m.parameters())))
        self.assertNotIn("forward",vars(m[0]))
        n = nn.Sequential(layer(),layer())
        n.load_state_dict(m.state_dict())
        self.assertTrue(torch.equal(n(x),m(x)))

    def test_restores_even_on_failure(self):
        m = layer()
        old = deepcopy(m)
        x = torch.randn(3,11)
        with self.assertRaises(ValueError):
            with integer_training(m):
                with integer_training(m):
                    pass
        self.assertTrue(torch.equal(m(x),old(x)))
        with self.assertRaises(ValueError):
            with integer_training(m):
                m(x,1,2)
        self.assertNotIn("forward",vars(m))
        with self.assertRaises(ValueError):
            with integer_training(m,weight_bits=3):
                pass
        with self.assertRaises(ValueError):
            with integer_training(nn.Linear(3,2)):
                pass

    def test_optimizer_can_step_after_scope(self):
        m = layer()
        opt = torch.optim.AdamW(m.parameters())
        x = torch.randn(11)
        y = m(x)
        with integer_training(m):
            z = m(x)
        z.sum().backward()
        opt.step()
        self.assertFalse(torch.equal(m(x),y))
        with self.assertRaises(ValueError):
            integer_forward(nn.Linear(3,2),x)
