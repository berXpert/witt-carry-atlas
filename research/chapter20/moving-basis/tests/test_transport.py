"""Check against dense functions and an independent replay of gradient history."""
from copy import deepcopy
import unittest

import torch
from torch.nn import functional as F
from wittalgebra.observe import IOProjection
from wittmove.transport import EvolvingBasis, move_pair_
from wittmove.pairs import PairwiseBasis
from wittmove.subset import pack_logits,subset_nll


class Moves(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(107)
        torch.set_num_threads(1)
        self.m = IOProjection(torch.randn(4,7),torch.randn(5,4),torch.randn(5)).double()
        self.opt = torch.optim.AdamW(self.m.parameters(),lr=.003,betas=(.8,.93))
        self.x = torch.randn(13,7,dtype=torch.double)

    def step(self,control):
        self.opt.zero_grad()
        (self.m(self.x)-torch.randn(13,5)).square().mean().backward()
        torch.nn.utils.clip_grad_norm_(self.m.parameters(),1.)
        gu,gd = self.m.up.grad.clone(),self.m.down.grad.T.clone()
        control.observe()
        self.opt.step()
        prior,u = self.m(self.x).detach(),self.m.up.detach().clone()
        event = control.update()
        torch.testing.assert_close(prior,self.m(self.x))
        if event and event["changed"]:
            self.assertIsNone(self.m.up.grad)
            self.assertIsNone(self.m.down.grad)
            self.assertIsNotNone(self.m.bias.grad)
        r = torch.linalg.lstsq(u,self.m.up.detach()).solution
        return event,gu,gd,r

    def replay(self,control,count,window=0):
        history = [[],[]]
        for i in range(1,count+1):
            event,gu,gd,r = self.step(control)
            for j,(p,g,t) in enumerate(((self.m.up,gu,torch.linalg.inv(r).T),(self.m.down,gd,r))):
                h = history[j]
                h.append(g)
                expected = None
                if event:
                    self.assertEqual(event["changed"],[""])
                    if window and i>window:
                        # Only the diagonal before this window is retained.
                        expected = sum(.07*.93**k*(v@t).square() for k,v in enumerate(h[::-1][:window]))
                        expected += sum(.07*.93**k*(v.square()@t.square())
                                        for k,v in enumerate(h[::-1][window:],window))
                    h[:] = [v@t for v in h]
                mu = sum(.2*.8**k*v for k,v in enumerate(reversed(h)))
                if expected is None:
                    expected = sum(.07*.93**k*v.square() for k,v in enumerate(reversed(h)))
                state = self.opt.state[p]
                self.assertEqual(state["step"],i)
                torch.testing.assert_close(mu.T if j else mu,state["exp_avg"],rtol=1e-10,atol=1e-13)
                torch.testing.assert_close(expected.T if j else expected,state["exp_avg_sq"],
                                           rtol=1e-10,atol=1e-13)

    def test_exact_pairs_multiple_moves(self):
        control = PairwiseBasis(self.m,self.opt,interval=2,cutoff=0.,scale=1.12)
        self.replay(control,12)
        self.assertEqual(control.nbytes,8*2*(5+7))

    def test_exact_scaling(self):
        control = PairwiseBasis(self.m,self.opt,interval=2,angle=0.,scale=1.04)
        self.replay(control,10)
        self.assertEqual(control.nbytes,0)

    def test_full_window(self):
        self.replay(EvolvingBasis(self.m,self.opt,interval=4,window=4,policy="periodic"),4)

    def test_partial_window(self):
        self.replay(EvolvingBasis(self.m,self.opt,interval=8,window=4,policy="periodic"),8,4)

    def test_change_or_abstain(self):
        ctrl = EvolvingBasis(self.m,self.opt,interval=4,window=4,threshold=1.)
        for _ in range(4):
            event,*_ = self.step(ctrl)
        self.assertFalse(event["changed"])
        with self.assertRaises(RuntimeError):
            ctrl.update()
        prior = self.m(self.x)
        r = torch.eye(4).roll(1,0).double()
        v = self.opt.state[self.m.up]["exp_avg_sq"].clone()
        move_pair_(self.m,r,self.opt)
        torch.testing.assert_close(self.opt.state[self.m.up]["exp_avg_sq"],v@r)
        move_pair_(self.m,r.T,self.opt,state="reset")
        torch.testing.assert_close(prior,self.m(self.x))
        self.assertNotIn(self.m.up,self.opt.state)
        self.assertIn(self.m.bias,self.opt.state)

    def test_errors(self):
        old = deepcopy(self.m.state_dict())
        for r in (torch.full((4,4),float("nan")),torch.zeros(4,4),torch.eye(5)):
            with self.assertRaises(ValueError):
                move_pair_(self.m,r,self.opt)
        torch.testing.assert_close(old,self.m.state_dict())
        for cls in (PairwiseBasis,EvolvingBasis):
            with self.assertRaises(ValueError):
                cls(self.m,torch.optim.SGD(self.m.parameters()))
            with self.assertRaises(RuntimeError):
                cls(self.m,self.opt).update()
        with self.assertRaises(RuntimeError):
            PairwiseBasis(self.m,self.opt).observe()
        odd = IOProjection(torch.randn(3,7),torch.randn(5,3),torch.randn(5))
        with self.assertRaises(ValueError):
            PairwiseBasis(odd,torch.optim.AdamW(odd.parameters()))

    def test_subset_values_and_gradients(self):
        z = torch.randn(8,13,dtype=torch.double)*4
        y = torch.tensor([1,3,2,10,6,7,8,9])
        idx = torch.tensor([6,3,7,10])
        delta = torch.randn(8,len(idx),dtype=torch.double,requires_grad=True)
        packed = pack_logits(z,y,idx)
        out = subset_nll(delta,packed)
        full = z.clone()
        full[:,idx] += delta
        ref = F.cross_entropy(full,y,reduction="none")
        torch.testing.assert_close(ref,out)
        grad = lambda x:torch.autograd.grad(x.sum(),delta)[0]
        torch.testing.assert_close(grad(ref),grad(out))
        with self.assertRaises(ValueError):
            pack_logits(z,y,torch.tensor([2,2]))

    def test_resume(self):
        ctrl = PairwiseBasis(self.m,self.opt,interval=3,cutoff=0.)
        for _ in range(5):
            self.step(ctrl)
        model = deepcopy(self.m.state_dict())
        state = deepcopy(self.opt.state_dict())
        memo = ctrl.state_dict()
        seed = torch.get_rng_state()
        for _ in range(4):
            self.step(ctrl)
        ref = deepcopy(self.m.state_dict())
        self.setUp()
        self.m.load_state_dict(model)
        ctrl = PairwiseBasis(self.m,self.opt,interval=3,cutoff=0.)
        with self.assertRaises(ValueError):
            ctrl.load_state_dict(memo)
        self.opt.load_state_dict(state)
        ctrl.load_state_dict(memo)
        torch.set_rng_state(seed)
        for _ in range(4):
            self.step(ctrl)
        torch.testing.assert_close(ref,self.m.state_dict(),rtol=0,atol=0)
