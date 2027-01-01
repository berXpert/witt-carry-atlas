import unittest

import torch
from wittrank import Config

from witttree import TreeProjection
from witttree.allocate import RankController,_gain,_resize
from witttree.model import TreeLM,projections


class AllocationTest(unittest.TestCase):
    def setUp(self):
        torch.set_num_threads(1)
        torch.manual_seed(81)
        self.m = TreeLM(Config(width=16,vocab=8,context=4,groups=(4,)*5),
                        ({2:2,4:1},)*5)
        self.opt = torch.optim.AdamW(self.m.parameters())

    def test_hook_covers_sliced_qkv_and_preserves_budget(self):
        m,opt = self.m,self.opt
        ctl = RankController(m)
        n = sum(p.numel() for p in m.parameters())
        for step in range(4):
            opt.zero_grad(set_to_none=True)
            ctl.capture()
            x = torch.randint(8,(3,4))
            m(x,x).square().mean().backward()
            for _,_,p in projections(m):
                tiles = ctl.grads[p].reshape(p.parts,p.g,p.bo,p.g,p.bi)
                torch.testing.assert_close(tiles.diagonal(dim1=1,dim2=3).movedim(-1,0),
                                           p.blocks.grad)
            opt.step()
            ctl.rebalance(opt,step)
            self.assertFalse(ctl.hooks or ctl.grads)
            self.assertEqual(sum(p.numel() for p in m.parameters()),n)
            self.assertEqual(set(opt.param_groups[0]["params"]),set(m.parameters()))
            self.assertTrue(set(opt.state)<=set(m.parameters()))
            self.assertEqual(sum(m.config.ranks),15)
            self.assertEqual(m.config.ranks,tuple(sum(row.values()) for row in m.layout))
        self.assertNotEqual(m.layout,({2:2,4:1},)*5)

    def test_marginal_score(self):
        grad = torch.randn(3,16,8)
        for h in (1,2,4):
            rects = []
            for i in range(h):
                j = i^1 if h>1 else i
                rects.append(grad[:,i*(16//h):(i+1)*(16//h),
                                   j*(8//h):(j+1)*(8//h)].flatten(0,1))
            expected = sum(torch.linalg.svdvals(x).square() for x in rects)
            torch.testing.assert_close(_gain(grad,h),expected)

    def test_pruning_and_adam_state(self):
        p = TreeProjection(16,16,4,{2:2})
        opt = torch.optim.AdamW(p.parameters(),amsgrad=True)
        p(torch.randn(2,16)).sum().backward()
        opt.step()
        e = p.edges["2"]
        with torch.no_grad():
            e.down.zero_()
            e.down[0,1] = 1
            e.down[1,0] = 1
            e.up.fill_(1)
            e.up[1,:,:,1] = 4
            state = opt.state[e.down]["exp_avg"]
            state[:,1].fill_(2)
        _resize(p,2,1,opt)
        new = p.edges["2"]
        self.assertTrue(torch.equal(new.down,e.down[:,1:]))
        self.assertTrue(torch.equal(new.up,e.up[:,:,:,1:]))
        self.assertNotIn(e.up,opt.state)
        self.assertTrue((opt.state[new.down]["exp_avg"]==2).all())
        weight = p.matrix()
        _resize(p,2,3,opt)
        torch.testing.assert_close(weight,p.matrix())
        self.assertFalse(opt.state[p.edges["2"].up]["max_exp_avg_sq"][...,1:].any())

    def test_invalid_capture_and_saturated_module(self):
        ctl = RankController(self.m)
        ctl.capture()
        with self.assertRaises(RuntimeError):
            ctl.capture()
        ctl.cancel()
        with self.assertRaises(RuntimeError):
            ctl.rebalance(self.opt,0)
        with self.assertRaises(ValueError):
            ctl.rebalance(torch.optim.SGD(self.m.parameters(),lr=.01),0)
        m = TreeLM(self.m.config,({1:16},{1:2},{},{},{}))
        ctl = RankController(m,levels_mode="online_mix")
        opt = torch.optim.AdamW(m.parameters())
        for i,_,p in projections(m):
            ctl.grads[p] = torch.full((p.parts,p.o,p.i),float(i==0))
        ctl.rebalance(opt,1)
        self.assertLessEqual(max(m.config.ranks),16)
        self.assertEqual(sum(m.config.ranks),18)
