import unittest

import torch
from torch.nn import functional as F

from wittmove.gpt2 import ResidualProjection,guarded_update
from wittmove.transport import EvolvingBasis


class GPT2ProjectionTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(35)
        self.w = torch.randn(12,24,dtype=torch.double)
        self.b = torch.randn(12,dtype=torch.double)
        self.x = torch.randn(3,8,24,dtype=torch.double)

    def test_exact_initialization_and_trainable_size(self):
        for rank in (1,4,12):
            m = ResidualProjection(self.w,self.b,rank)
            torch.testing.assert_close(m(self.x),F.linear(self.x,self.w,self.b),atol=1e-12,rtol=1e-12)
            self.assertFalse(m.residual.requires_grad)
            self.assertEqual(sum(p.numel() for p in m.parameters()),rank*36+12)
            torch.testing.assert_close(m.active.up.norm(dim=0),m.active.down.norm(dim=1))
            self.assertNotEqual(m.merged()[1].data_ptr(),m.active.bias.data_ptr())

    def test_cached_training_and_merged_gpt2_layout(self):
        m = ResidualProjection(self.w,self.b,4)
        opt = torch.optim.AdamW(m.parameters(),lr=.02)
        controller = EvolvingBasis(m,opt,interval=4,window=4,policy="periodic")
        carry = F.linear(self.x,m.residual)
        initial = m(self.x).detach()
        for _ in range(5):
            opt.zero_grad(set_to_none=True)
            cached = carry+m.active(self.x)
            torch.testing.assert_close(cached,m(self.x))
            cached.square().mean().backward()
            controller.observe()
            opt.step()
            before = m(self.x).detach()
            controller.update()
            torch.testing.assert_close(before,m(self.x))
        self.assertGreater(float((initial-m(self.x).detach()).norm()),.1)
        w,b = m.merged()
        torch.testing.assert_close(self.x@w.T+b,m(self.x))

    def test_invalid(self):
        for w,b,k in ((self.w,self.b,0),(self.w,self.b,13),
                      (self.w,self.b[:3],3),(self.w.float(),self.b,2),
                      (self.w,self.b*float("nan"),2)):
            with self.assertRaises(ValueError):
                ResidualProjection(w,b,k)


    def test_rollback_restores_full_state(self):
        from copy import deepcopy
        m = ResidualProjection(self.w,self.b,4).active.eval()
        opt = torch.optim.AdamW(m.parameters(),lr=.005)
        controller = EvolvingBasis(m,opt,interval=4,window=4,policy="periodic")
        def objective(layer,x):
            return layer(x).square().mean()
        for _ in range(4):
            opt.zero_grad(set_to_none=True)
            objective(m,self.x).backward()
            controller.observe()
            opt.step()
            snapshot = deepcopy((m.state_dict(),opt.state_dict()))
            # Identical constant scoring loss on both branches forces rejection.
            def forced(layer,batch):
                return objective(layer,batch) if batch is not None else torch.tensor(1.)
            event = guarded_update(controller,m,forced,[self.x],None)
        self.assertFalse(event["accepted"])
        self.assertEqual(event["changed"],[])
        torch.testing.assert_close(snapshot,(m.state_dict(),opt.state_dict()),rtol=0,atol=0)
        self.assertFalse(controller.pending)

    def test_positive_gate_keeps_real_update_not_trial(self):
        m = ResidualProjection(self.w,self.b,4).active.eval()
        opt = torch.optim.AdamW(m.parameters(),lr=.005)
        controller = EvolvingBasis(m,opt,interval=4,window=4,policy="periodic")
        def objective(layer,x):
            return layer(x).square().mean()
        scores = iter((torch.tensor(2.),torch.tensor(1.)))
        for _ in range(4):
            opt.zero_grad(set_to_none=True)
            objective(m,self.x).backward()
            controller.observe()
            opt.step()
            def forced(layer,batch):
                return objective(layer,batch) if batch is not None else next(scores)
            before = m(self.x).detach()
            event = guarded_update(controller,m,forced,[self.x],None)
        self.assertTrue(event["accepted"])
        self.assertEqual(int(opt.state[m.up]["step"]),4)
        torch.testing.assert_close(before,m(self.x))
