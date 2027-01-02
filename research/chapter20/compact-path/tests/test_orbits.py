"""Run independent full-width AdamW as a reference, including nonuniform copies."""
from copy import deepcopy
import unittest

import torch
from torch import nn
from wittalgebra.observe import IOProjection
from wittstep.orbits import (OrbitProjection,expand_orbits,find_orbits,fold_orbits,
                             orbit_clip_)


def redundant():
    idx = torch.tensor([2,0,2,0,1,2])
    signs = torch.tensor([-1.,1.,1.,-1.,1.,-1.])
    d = torch.randn(3,7)[idx]*signs[:,None]
    u = torch.randn(12,3)[:,idx]*signs
    return IOProjection(d.double(),u.double(),torch.randn(12).double(),parts=3)


def warm(m,opt,n):
    # Build an exact symmetric warm fixture. Independent GEMM rows may round
    # differently. Only this setup step copies gradients, never the test rollout.
    plan = find_orbits(m[0])
    m(torch.randn(n,7,dtype=torch.double)).square().mean().backward()
    for j,(label,sign) in enumerate(zip(plan.groups,plan.signs)):
        i = plan.representatives[label]
        m[0].down.grad[j] = sign*m[0].down.grad[i]
        m[0].up.grad[:,j] = sign*m[0].up.grad[:,i]
    opt.step()
    opt.zero_grad(set_to_none=True)


def adam(m):
    return torch.optim.AdamW([{"params":[m[0].down],"lr":.003},
                              {"params":[m[0].up,m[0].bias,*m[2].parameters()],"lr":.005}],
                             weight_decay=.04,amsgrad=True)


class SignedOrbits(unittest.TestCase):
    def setUp(self):
        torch.set_num_threads(1)
        torch.manual_seed(781)
        self.m = nn.Sequential(redundant(),nn.Tanh(),nn.Linear(12,5).double())

    def test_exact_keys_and_slices(self):
        src = self.m[0]
        plan = find_orbits(src)
        self.assertEqual(plan.representatives,(0,1,4))
        self.assertEqual(plan.groups,(0,1,0,1,2,0))
        self.assertEqual(plan.signs,(1,1,-1,-1,1,1))
        self.assertEqual(plan.counts,(3,2,1))
        reduced,_,_ = fold_orbits(src)
        x = torch.randn(11,7,dtype=torch.double)
        torch.testing.assert_close(src(x,1,3),reduced(x,1,3))
        with self.assertRaises(ValueError):
            reduced(x,1,4)
        copy,_ = expand_orbits(reduced)
        torch.testing.assert_close(src.state_dict(),copy.state_dict(),atol=0,rtol=0)
        with torch.no_grad():
            src.up[0,2] += 1e-12
            src.down[3] *= -1
        self.assertEqual(find_orbits(src).counts,(2,1,1,1,1))

    def test_state_is_part_of_the_signature(self):
        m = self.m
        opt = adam(m)
        warm(m,opt,19)
        self.assertEqual(find_orbits(m[0],opt).removed,3)
        for p,idx in ((m[0].down,(0,1)),(m[0].up,(1,0))):
            for slot in ("exp_avg","exp_avg_sq","max_exp_avg_sq"):
                t = opt.state[p][slot]
                old = t[idx].item()
                t[idx] += .1
                self.assertEqual(find_orbits(m[0],opt).removed,2)
                t[idx] = old

    def test_warm_optimizer_round_trip(self):
        ref = self.m
        opt = adam(ref)
        # Warm up and form a nontrivial state before collapsing.
        warm(ref,opt,25)
        compact,other,plans = fold_orbits(ref,opt)
        self.assertEqual(plans["0"].removed,3)
        self.assertIsInstance(compact[0],OrbitProjection)
        self.assertFalse(any(a is b for a in ref.parameters() for b in compact.parameters()))
        for j in range(17):
            inputs = torch.randn(19,7,dtype=torch.double)
            target = torch.randn(19,5,dtype=torch.double)
            outputs = []
            for model in (ref,compact):
                x = inputs.clone().requires_grad_()
                out = model(x)
                (out-target).square().sum().backward()
                outputs.append((out,x.grad))
            torch.testing.assert_close(*outputs,atol=1e-11,rtol=1e-11)
            cap = .3 if j%2 else 1e9
            a = nn.utils.clip_grad_norm_(ref.parameters(),cap)
            b = orbit_clip_(compact,cap)
            torch.testing.assert_close(a,b,atol=1e-10,rtol=1e-10)
            torch.testing.assert_close(ref[0].down.grad[[0,1,4]],compact[0].down.grad,
                                       atol=1e-9,rtol=1e-10)
            torch.testing.assert_close(ref[0].up.grad[:,[0,1,4]],compact[0].up.grad,
                                       atol=1e-9,rtol=1e-10)
            for optimizer in (opt,other):
                optimizer.step()
                optimizer.zero_grad(set_to_none=True)
            full,restored = expand_orbits(compact,other)
            torch.testing.assert_close(ref.state_dict(),full.state_dict(),atol=1e-10,rtol=1e-10)
            torch.testing.assert_close(opt.state_dict(),restored.state_dict(),atol=1e-9,rtol=1e-10)

    def test_negative_controls(self):
        layer = self.m[0]
        with torch.no_grad():
            # Only the down rows cancel. Their gradients would have opposite symmetry.
            layer.up[:,2] *= -1
            layer.up[:,5] *= -1
        self.assertEqual(find_orbits(layer).removed,2)
        with torch.no_grad():
            layer.down[2,1] = float("inf")
        with self.assertRaises(ValueError):
            find_orbits(layer)

    def test_reject_wrong_optimizer_or_partial_gradient(self):
        m = self.m
        with self.assertRaises(ValueError):
            fold_orbits(m,torch.optim.SGD(m.parameters()))
        with self.assertRaises(ValueError):
            fold_orbits(m,adam(deepcopy(m)))
        with self.assertRaises(ValueError):
            fold_orbits(nn.Sequential(m[0],m[0]))
        m[0].down.grad = torch.ones_like(m[0].down)
        with self.assertRaises(ValueError):
            fold_orbits(m)

    def test_unclipped_accumulation_and_other_layers(self):
        ref = self.m
        physical,_,_ = fold_orbits(ref)
        for _ in range(3):
            x = torch.randn(12,7,dtype=torch.double)
            ref(x).square().sum().backward()
            physical(x).square().sum().backward()
        orbit_clip_(physical)
        torch.testing.assert_close(ref[0].down.grad[[0,1,4]],physical[0].down.grad)
        torch.testing.assert_close(ref[0].up.grad[:,[0,1,4]],physical[0].up.grad)
        torch.testing.assert_close(ref[2].weight.grad,physical[2].weight.grad)
        physical[0].down.grad.mul_(float("inf"))
        with self.assertRaises(ValueError):
            orbit_clip_(physical,1.)

    def test_ordered_gradients_and_output_slice(self):
        layer = self.m[0]
        reduced,_,_ = fold_orbits(layer,ordered=True)
        a = torch.randn(3,5,7,dtype=torch.double,requires_grad=True)
        b = a.detach().clone().requires_grad_()
        u,v = layer(a,1,3),reduced(b,1,3)
        torch.testing.assert_close(u,v)
        u.square().mean().backward()
        v.square().mean().backward()
        torch.testing.assert_close(a.grad,b.grad)
        torch.testing.assert_close(nn.utils.clip_grad_norm_(layer.parameters(),.01),
                                   orbit_clip_(reduced,.01))
        torch.testing.assert_close(layer.down.grad[[0,1,4]],reduced.down.grad)
        torch.testing.assert_close(layer.up.grad[:,[0,1,4]],reduced.up.grad)
        torch.testing.assert_close(layer.bias.grad,reduced.bias.grad)

    def test_unsigned_zero_and_mismatched_first_sign(self):
        m = IOProjection(torch.zeros(3,5),torch.zeros(4,3),torch.zeros(4))
        opt = torch.optim.AdamW(m.parameters())
        m.down.grad = torch.ones_like(m.down)
        m.down.grad[1].neg_()
        m.up.grad = torch.zeros_like(m.up)
        opt.step()
        opt.zero_grad(set_to_none=True)
        self.assertEqual(find_orbits(m,opt).signs,(1,-1,1))
        opt.state[m.down]["exp_avg"][1].neg_()
        self.assertEqual(find_orbits(m,opt).counts,(2,1))
