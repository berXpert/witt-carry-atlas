from copy import deepcopy
from unittest import TestCase
from unittest.mock import patch

import torch
from torch import nn
from wittalgebra.observe import IOProjection
from wittmove.rank import redistribute_ranks_


def loss(model,batch):
    x,y = batch
    return (model(x)-y).square().mean()


class RankTransfers(TestCase):
    def setUp(self):
        torch.manual_seed(41)
        def affine(i,o,r):
            return IOProjection(torch.randn(r,i)*.25,torch.randn(o,r)*.3,torch.zeros(o))
        self.model = nn.Sequential(affine(12,12,4),nn.Tanh(),affine(12,12,4),
                                   nn.SiLU(),affine(12,9,4),nn.Tanh(),affine(9,12,4)).double().eval()
        self.data = [tuple(torch.randn(2,20,12,dtype=torch.double)) for _ in range(4)]
        self.opt = torch.optim.AdamW(self.model.parameters(),lr=.003,amsgrad=True)
        self.step()

    def step(self):
        self.opt.zero_grad(set_to_none=True)
        loss(self.model,self.data[3]).backward()
        self.opt.step()
        self.opt.zero_grad(set_to_none=True)

    def probe(self,m):
        return m(self.data[2][0])

    def move(self,probe=None,**kwargs):
        return redistribute_ranks_(self.model,self.opt,loss,self.data[:2],
                                   self.probe if probe is None else probe,**kwargs)

    def test_adam_and_budget(self):
        old_budget = sum(p.numel() for p in self.model.parameters())
        old = {n:(m.up,m.down) for n,m in self.model.named_modules() if isinstance(m,IOProjection)}
        states = {p:deepcopy(row) for p,row in self.opt.state.items()}
        original = self.probe(self.model).detach()
        result = self.move(max_move=1,max_error=100)
        self.assertEqual(result.recycled_scalars,45)
        self.assertEqual(len(result.moves),2)
        self.assertEqual(old_budget,sum(p.numel() for p in self.model.parameters()))
        self.assertSetEqual(set(self.model.parameters()),set(self.opt.state))
        self.assertSetEqual(set(self.model.parameters()),set(self.opt.param_groups[0]["params"]))
        relative = float((self.probe(self.model).detach()-original).norm()/original.norm())
        self.assertAlmostEqual(result.relative_error,relative)
        for donor,target,k,cost in result.moves:
            self.assertNotEqual(donor,target)
            for name in (donor,target):
                mod = self.model.get_submodule(name)
                oldup,olddown = old[name]
                if name==target:
                    keep = list(range(len(olddown)))
                    self.assertTrue(torch.all(mod.up[:,-1]==0))
                    self.assertGreater(float(mod.down[-1].norm().detach()),0)
                    torch.testing.assert_close(mod.up@mod.down,oldup@olddown)
                    torch.testing.assert_close(olddown@mod.down[-1],torch.zeros_like(olddown[:,0]))
                else:
                    keep = [int((olddown==v).all(1).nonzero()[0]) for v in mod.down]
                for p,prev,axis in ((mod.up,oldup,1),(mod.down,olddown,0)):
                    state = self.opt.state[p]
                    ref = states[prev]
                    torch.testing.assert_close(state["step"],ref["step"])
                    for key in ("exp_avg","exp_avg_sq","max_exp_avg_sq"):
                        torch.testing.assert_close(state[key].narrow(axis,0,len(keep)),
                                                   ref[key].index_select(axis,torch.tensor(keep)))
                        if name==target:
                            self.assertEqual(int(state[key].select(axis,-1).count_nonzero()),0)
        self.step()
        for p in self.model.parameters():
            self.assertTrue(torch.isfinite(p).all())

    def test_bound_rollback(self):
        before = list(self.model.parameters())
        expected = self.probe(self.model).detach()
        result = self.move(max_move=3,max_error=0)
        self.assertFalse(result.moves)
        self.assertEqual(result.recycled_scalars,0)
        self.assertEqual(result.before,result.after)
        self.assertEqual(list(self.model.parameters()),before)
        torch.testing.assert_close(self.probe(self.model),expected)
        self.assertGreater(len(result.attempts),2)

    def test_exception_rolls_back_both_groups(self):
        initial = list(self.model.parameters())
        state = self.opt.state
        count = 0
        def raising(model):
            nonlocal count
            count += 1
            if count==3:
                raise RuntimeError("probe exception")
            return self.probe(model)
        with self.assertRaisesRegex(RuntimeError,"probe exception"):
            self.move(raising,max_error=100)
        self.assertEqual(list(self.model.parameters()),initial)
        self.assertSetEqual(set(initial),set(state))
        self.step()

    def test_control_and_no_signal(self):
        before = list(self.model.parameters())
        no_signal = redistribute_ranks_(self.model,self.opt,lambda m,b:loss(m,b)*0,
                                        self.data[:1],self.probe)
        self.assertEqual(no_signal.recycled_scalars,0)
        self.assertEqual(list(self.model.parameters()),before)
        local = self.move(policy="local",max_move=2,max_error=100)
        self.assertTrue(local.moves)
        self.assertEqual(local.before,local.after)
        self.step()

    def test_hook_cleanup_and_invalid_inputs(self):
        with self.assertRaises(ValueError):
            self.move(min_rank=5)
        with self.assertRaises(ValueError):
            self.move(policy="incorrect")
        with self.assertRaises(ValueError):
            self.move(max_move=0)
        with self.assertRaises(ValueError):
            redistribute_ranks_(self.model,self.opt,lambda m,b:m(b[0]),self.data[:1],self.probe)
        self.assertTrue(all(not m._forward_hooks for m in self.model))
        loss(self.model,self.data[0]).backward()
        with self.assertRaisesRegex(ValueError,"zero_grad"):
            self.move()
        self.opt.zero_grad(set_to_none=True)
        self.model.train()
        with self.assertRaises(ValueError):
            self.move()

    def test_gradient_payload_limit(self):
        def forbidden(model):
            raise AssertionError("a rejected fit ran the model")
        with self.assertRaisesRegex(ValueError,"max_gradient_bytes"):
            self.move(forbidden,max_gradient_bytes=1)
        estimate = 8*(12*12*2+12*9*2)
        update = self.move(max_gradient_bytes=estimate,max_error=100)
        self.assertTrue(update.moves)

    def test_backoff_and_rollback_preserve_next_step(self):
        start = self.model[0].up.shape[1]
        def restrictive_probe(model):
            ranks = [len(layer.down) for layer in model if isinstance(layer,IOProjection)]
            return torch.tensor([1.+sum(minimum<start-1 for minimum in ranks)])
        report = self.move(probe=restrictive_probe,max_move=3,max_error=.01)
        self.assertEqual([m[2] for m in report.moves],[1,1])
        self.assertEqual([t[2] for t in report.attempts],[3,1,3,1])
        self.step()

    def test_release(self):
        count = sum(p.numel() for p in self.model.parameters())
        update = self.move(policy="release",max_move=1,max_error=100,max_gradient_bytes=0)
        self.assertEqual(update.recycled_scalars,0)
        self.assertEqual(update.released_scalars,45)
        self.assertEqual(count-sum(p.numel() for p in self.model.parameters()),45)
        self.assertTrue(all(move[1] is None for move in update.moves))
        self.step()


    def test_svd_fallback(self):
        with patch("torch.linalg.svd",side_effect=torch.linalg.LinAlgError("no convergence")):
            update = self.move(max_move=1,max_error=100)
        self.assertEqual(update.recycled_scalars,45)
        self.step()

    def test_multiple_groups_and_second_edit(self):
        params = list(self.model.parameters())
        self.opt = torch.optim.AdamW([dict(params=params[::2],lr=.001),
                                      dict(params=params[1::2],lr=.01)])
        self.step()
        def group_names():
            names = {p:n for n,p in self.model.named_parameters()}
            return [[names[p] for p in g["params"]] for g in self.opt.param_groups]
        initial = group_names()
        for policy in ("random","release"):
            result = self.move(policy=policy,max_move=1,max_error=100)
            self.assertTrue(result.moves)
            self.assertEqual(group_names(),initial)
            self.assertSetEqual(set(self.model.parameters()),set(self.opt.state))
            self.step()
