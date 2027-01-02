"""Regression checks for automatic trajectory selection and reversible frames."""
from copy import deepcopy
import unittest
import torch
from torch import nn

from wittalgebra.observe import IOProjection
from wittpath.frames import (discover,frame_model,install_,materialize,rounded,
                             scales,simulate)
from wittpath.selection import select_path


def layer(d,k,o):
    return IOProjection(torch.randn(k,d),torch.randn(o,k),torch.randn(o))


def opt(m):
    return torch.optim.AdamW(m.parameters(),lr=.004)


def update(m,o,b,j):
    o.zero_grad(set_to_none=True)
    m(b).square().mean().backward()
    torch.nn.utils.clip_grad_norm_(m.parameters(),.1)
    o.step()


class FrameChecks(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(38)
        torch.set_num_threads(1)
        self.m = nn.Sequential(layer(7,5,9),nn.Tanh(),layer(9,3,4))
        self.f = frame_model(self.m)
        self.batches = [torch.randn(24,7) for _ in range(12)]
        self.x = self.batches[-1]
        self.probe = lambda m:m(self.x)

    def test_every_parameter_and_optimizer_slot(self):
        m,f = self.m,self.f
        a,b = opt(m),opt(f)
        for j,batch in enumerate(self.batches):
            v = {k:torch.exp2(torch.randint(-5,6,s.shape).float()) for k,s in scales(f).items()}
            install_(f,v)
            self.assertTrue(torch.equal(m(batch),f(batch)))
            update(m,a,batch,j)
            update(f,b,batch,j)
            for p,q in zip(m.parameters(),f.parameters()):
                self.assertTrue(torch.equal(p.grad,q.grad))
                self.assertTrue(torch.equal(p,q))
                for key in ("step","exp_avg","exp_avg_sq"):
                    self.assertTrue(torch.equal(a.state[p][key],b.state[q][key]))
        self.assertTrue(torch.equal(m(self.x),materialize(f)(self.x)))
        torch.testing.assert_close(m.state_dict(),materialize(f,canonical=True).state_dict(),rtol=0,atol=0)

    def test_naive_optimizer_diverges(self):
        install_(self.f,{k:4*s for k,s in scales(self.f).items()})
        naive = materialize(self.f)
        self.assertTrue(torch.equal(naive(self.x),self.m(self.x)))
        update(naive,opt(naive),self.x,1)
        update(self.m,opt(self.m),self.x,1)
        self.assertGreater(float((naive(self.x)-self.m(self.x)).detach().norm()),1e-4)

    def test_no_side_effects_and_selection(self):
        f = self.f
        o = opt(f)
        update(f,o,self.x,0)
        before = deepcopy((f.state_dict(),o.state_dict(),[p.grad for p in f.parameters()]))
        rng = torch.get_rng_state()
        def step(m,opt,j):
            torch.rand(1)
            update(m,opt,self.batches[j],j)
        r = discover(f,self.probe,optimizer=o,advance=step,horizons=(0,1,3))
        self.assertTrue(torch.equal(rng,torch.get_rng_state()))
        torch.testing.assert_close(before,(f.state_dict(),o.state_dict(),[p.grad for p in f.parameters()]),
                                   rtol=0,atol=0)
        for k,v in r.values.items():
            self.assertEqual(min(r.errors[k].values()),r.errors[k][r.methods[k]])
            self.assertTrue(torch.equal(v.log2(),v.log2().round()))
        install_(f,r.values)
        self.assertFalse(any(m._forward_pre_hooks for m in f.modules()))

    def test_precision_and_restoration(self):
        f,x = self.f,self.x
        orig = scales(f)
        with self.assertRaisesRegex(RuntimeError,"exit test"):
            with simulate(f,values={k:v*4 for k,v in orig.items()}):
                self.assertTrue(torch.isfinite(f(x)).all())
                self.assertFalse(torch.equal(f(x),self.m(x)))
                raise RuntimeError("exit test")
        torch.testing.assert_close(orig,scales(f))
        self.assertTrue(torch.equal(f(x),self.m(x)))
        y = torch.tensor([[0.,0.,0.],[-7.,2.4,5.]])
        self.assertTrue(torch.equal(rounded(y,4),y.round()))

    def test_slices_and_invalid_scale(self):
        m = layer(7,5,12)
        m.parts,m.o = 3,4
        f = frame_model(m)
        self.assertTrue(torch.equal(m(self.x,1,3),f(self.x,1,3)))
        s = scales(self.f)
        bad = {k:v*2 for k,v in s.items()}
        bad["2"][0] = float("inf")
        with self.assertRaises(ValueError):
            install_(self.f,bad)
        torch.testing.assert_close(s,scales(self.f))
        with self.assertRaises(ValueError):
            discover(f,self.probe,horizons=(0,1))
        with self.assertRaises(ValueError):
            discover(f,self.probe,bits=1)
        with self.assertRaises(ValueError):
            frame_model(nn.Sequential(m,m))

    def test_match_dynamics_and_keep_candidate(self):
        install_(self.f,{k:v*8 for k,v in scales(self.f).items()})
        naive = materialize(self.f)
        self.assertTrue(torch.equal(naive(self.x),self.f(self.x)))
        candidates = {"naive":naive,"frame":self.f}
        old = deepcopy(naive.state_dict())
        r = select_path(self.m,candidates,batches=self.batches,optimizer=opt,
                        probe=self.probe,advance=update,horizons=(1,4,9),center=True)
        self.assertEqual(r.choice,"frame")
        self.assertEqual(r.scores["frame"],0.)
        self.assertGreater(r.scores["naive"],0.)
        torch.testing.assert_close(old,naive.state_dict(),rtol=0,atol=0)
        with self.assertRaises(ValueError):
            select_path(self.m,candidates,batches=self.batches,optimizer=opt,
                        probe=self.probe,advance=lambda *a:None)

    def test_pack(self):
        from wittpath.packing import pack4
        for k in (1,4,9,384):
            x = torch.randn(2,3,k)
            x[0,0].zero_()
            stored = pack4(x)
            self.assertEqual(stored.nbytes,6*((k+1)//2+4))
            self.assertEqual(stored.codes.dtype,torch.uint8)
            self.assertTrue(torch.equal(stored.unpack(),rounded(x,4)))
        with self.assertRaises(ValueError):
            pack4(torch.tensor([1.,float("nan")]))
