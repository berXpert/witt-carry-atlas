"""Independent checks for train-time coordinate changes and their rollback."""
import copy
import io
import unittest

import torch
from witthier import Hierarchy,OrderedProjection
from witthier.model import HierarchyLM
from wittrank import Config
from witttree import TreeProjection

from wittprobe.rewire import Rewire,Swap,compact_lm


class RewireTest(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(58)
        torch.set_num_threads(1)
        layer = TreeProjection(12,16,4,{2:3,4:2},parts=3).double()
        with torch.no_grad():
            for edge in layer.edges.values():
                edge.up.normal_()
        plan = Hierarchy(tuple(torch.randperm(16).tolist()),tuple(torch.randperm(12).tolist()),4)
        self.p = OrderedProjection(layer,plan,torch.randn(48,dtype=torch.float64))
        self.c = Rewire(self.p)
        self.x = torch.randn(3,5,12,dtype=torch.float64,requires_grad=True)

    def test_local_derivative_both_axes_and_qkv_parts(self):
        x,p,c = self.x,self.p,self.c
        # Q uses a different input from KV, as in decoder cross attention.
        def f():
            return torch.cat((p(x,0,1),p(x.flip(-1),1,3)),-1)
        with c.observe():
            y = f()
            grad = y.sin().detach()
            y.backward(grad)
        for axis,k in (("in",7),("out",13)):
            swap = Swap("",axis,1,k,0)
            c.apply([swap])
            after = f()
            c.apply([swap])
            torch.testing.assert_close(f(),y,rtol=0,atol=0)
            # The interpolation of projected vectors is exactly linear
            # along one coordinate exchange with all other weights fixed.
            gain = (grad*(y-after)).sum()
            torch.testing.assert_close(c._scores["",axis][1,k],gain)
        proposal, = c.propose()
        width = p.o if proposal.axis=="out" else p.i
        self.assertNotEqual(proposal.left//(width//p.g),proposal.right//(width//p.g))

    def test_keeps_coefficients_and_optimizer_moments(self):
        opt = torch.optim.AdamW(self.p.parameters(),lr=.001)
        self.p(self.x).square().mean().backward()
        opt.step()
        state = copy.deepcopy(opt.state_dict())
        params = {p:p.detach().clone() for p in self.p.parameters()}
        with self.c.observe():
            self.p(self.x).square().mean().backward()
        original = self.p.hierarchy
        # Force a deterministic acceptance to test state and inverse ordering.
        def loss():
            return float(original==self.p.hierarchy)
        accepted,info = self.c.choose(loss)
        self.assertEqual(len(accepted),1)
        self.assertEqual(info,dict(before=1.,after=0.,forwards=2))
        for p,expected in params.items():
            self.assertTrue(torch.equal(p,expected))
        torch.testing.assert_close(opt.state_dict(),state,rtol=0,atol=0)
        self.c.apply(reversed(accepted))
        self.assertEqual(self.p.hierarchy,original)

    def test_failed_or_rejected_trial_rolls_back(self):
        c,p,x = self.c,self.p,self.x
        before = p.hierarchy
        for should_raise in (True,False):
            with c.observe():
                p(x).sum().backward()
            def closure():
                if should_raise and p.hierarchy!=before:
                    raise RuntimeError("failed trial")
                return int(p.hierarchy!=before)
            rng = torch.Generator().manual_seed(1)
            if should_raise:
                with self.assertRaisesRegex(RuntimeError,"failed trial"):
                    c.choose(closure,random_generator=rng)
            else:
                selected,_ = c.choose(closure,random_generator=rng)
                self.assertEqual(selected,[])
            self.assertEqual(p.hierarchy,before)
        with self.assertRaises(ValueError):
            c.apply([Swap("","in",0,5,0),Swap("","out",0,1,0)])
        self.assertEqual(p.hierarchy,before)
        with self.assertRaises(RuntimeError):
            c.propose()
        with self.assertRaises(RuntimeError):
            with c.observe():
                with c.observe():
                    pass
        self.assertFalse(p.tree._forward_hooks)

    def test_interleave_preserves_initial_factors(self):
        cfg = Config(width=16,vocab=6,context=5,groups=(4,)*5,rotation=1)
        layouts = ({},{},{2:3,4:1},{},{2:2})
        torch.manual_seed(35)
        a = compact_lm(cfg,layouts)
        torch.manual_seed(35)
        b = compact_lm(cfg,layouts,start="interleave")
        self.assertEqual(a.config.ranks,(0,0,4,0,2))
        for p,q in zip(a.parameters(),b.parameters()):
            self.assertTrue(torch.equal(p,q))
        self.assertEqual(b.layers[2].qkv.restore[:4].tolist(),[0,4,8,12])
        self.assertEqual(b.layers[1].reduce.take[:4].tolist(),[0,8,16,24])
        self.assertTrue(torch.equal(a.layers[2].out.take,b.layers[2].out.take))
        with self.assertRaises(ValueError):
            compact_lm(cfg,layouts,start="undefined")

    def test_model_roundtrip_after_update(self):
        cfg = Config(vocab=6,context=5,width=16,groups=(4,)*5,rank=(0,0,1,0,1),rotation=1)
        keys = [("qkv","out"),("expand","reduce"),("qkv","out"),("qkv","out"),("expand","reduce")]
        layout = {f"{j}.{name}":({2:1} if cfg.ranks[j] else {})
                  for j,names in enumerate(keys) for name in names}
        m = HierarchyLM(cfg,layout)
        c = Rewire(m)
        x = torch.randint(6,(3,5))
        with c.observe():
            m(x,x).square().mean().backward()
        swaps = c.propose()
        self.assertGreater(len(swaps),2)
        c.apply(swaps)
        stream = io.BytesIO()
        m.save(stream,"abcdef")
        stream.seek(0)
        loaded,abc = HierarchyLM.load(stream)
        self.assertEqual(abc,"abcdef")
        with torch.no_grad():
            torch.testing.assert_close(m.prepare()(x,x),loaded(x,x),rtol=0,atol=0)
            torch.testing.assert_close(m.dense()(x,x),loaded(x,x),atol=1e-5,rtol=1e-5)
