from copy import deepcopy
import platform
from shutil import which
import unittest
import torch
from torch import nn
from wittalgebra.observe import IOProjection
from wittdyn.frame import discover_frame
from wittdyn.stream import StreamAdamW,discover_program,_kernel


class FrameTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(35)
        self.net = IOProjection(torch.randn(3,5),torch.randn(4,3),torch.ones(4))
        self.opt = torch.optim.AdamW(self.net.parameters(),lr=.001)
        self.x = torch.randn(6,5)

    def test_needs_history(self):
        with self.assertRaises(ValueError):
            discover_frame(self.net,self.opt)
        with self.assertRaises(TypeError):
            discover_frame(self.net,torch.optim.SGD(self.net.parameters(),lr=.01))

    def warm(self):
        self.net(self.x).sum().backward()
        self.opt.step()
        self.opt.zero_grad(set_to_none=True)
        self.opt.state[self.net.up]["exp_avg_sq"].mul_(1024)

    def test_optimum(self):
        self.warm()
        frame = discover_frame(self.net,self.opt)
        s = frame.scales[""]
        self.assertTrue((s!=1).any())
        self.assertLess(frame.after,frame.before)
        a = self.opt.state[self.net.up]["exp_avg_sq"].double().sum(0)
        b = self.opt.state[self.net.down]["exp_avg_sq"].double().sum(1)
        for j in range(-6,7):
            self.assertTrue((a/s.double()**2+b*s.double()**2<=a/(4.**j)+b*(4.**j)).all())
        with self.assertRaises(ValueError):
            discover_frame(nn.Sequential(self.net,self.net),self.opt)

    def test_canonical_gradients(self):
        self.warm()
        frame = discover_frame(self.net,self.opt)
        x = self.x.requires_grad_()
        p = tuple(self.net.parameters())
        a = self.net(x)
        b = frame.call(self.net,x)
        self.assertTrue(torch.equal(a,b))
        self.assertTrue(torch.equal(frame.export(self.net)(x),a))
        left,right = [torch.autograd.grad(y.square().sum(),(*p,x)) for y in (a,b)]
        self.assertTrue(all(torch.equal(g,h) for g,h in zip(left,right)))
        with self.assertRaises(RuntimeError):
            frame.call(self.net,x,forward=lambda m,z:m(z).view(3))
        self.assertTrue(all(g is h for g,h in zip(p,self.net.parameters())))


@unittest.skipUnless(which("c++") and platform.system() in ("Darwin","Linux"),"C++17 compiler")
class OptimizerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try:
            discover_program()
        except RuntimeError as exc:
            raise unittest.SkipTest(str(exc))

    def test_shape_and_warm_step(self):
        torch.manual_seed(11)
        lengths = [1,2,6,16,24,31,32,63,64,80,128,384,512,1024,16384,393216,786432]
        p = [torch.randn(n) for n in lengths]
        q = [x.clone() for x in p]
        a = torch.optim.AdamW(p,lr=.0015)
        b = StreamAdamW(q,lr=.0015)
        for j in range(25):
            if j==8:
                b.load_state_dict(deepcopy(a.state_dict()))
            if j==17:
                b = b.as_torch()
            for i,(x,y) in enumerate(zip(p,q)):
                x.grad = y.grad = None if (j+i)%9==1 else torch.randn_like(x)*.001
            a.step()
            b.step()
            for x,y in zip(p,q):
                self.assertTrue(torch.equal(x,y))
                for k,v in a.state[x].items():
                    self.assertTrue(torch.equal(v,b.state[y][k]))

    def test_checkpoint(self):
        if not _kernel().half_available():
            self.skipTest("half support")
        for mode in ("rms16","raw16"):
            a = torch.randn(100)
            opt = StreamAdamW([a],storage=mode)
            a.grad = torch.linspace(1.e-7,.01,100)
            opt.step()
            self.assertEqual(opt.state[a]["exp_avg"].element_size(),2)
            normal = opt.as_torch().state[a]
            if mode=="rms16":
                self.assertGreater(normal["exp_avg_sq"][0].item(),0)
            else:
                self.assertEqual(normal["exp_avg_sq"][0].item(),0)
            b = a.clone()
            other = StreamAdamW([b],storage=mode)
            other.load_state_dict(deepcopy(opt.state_dict()))
            with self.assertRaises(ValueError):
                StreamAdamW([b]).load_state_dict(opt.state_dict())
            b.grad = a.grad.clone()
            opt.step()
            other.step()
            self.assertTrue(torch.equal(a,b))

    def test_options(self):
        with self.assertRaises(ValueError):
            StreamAdamW([torch.ones(4).double()])
        with self.assertRaises(ValueError):
            StreamAdamW([torch.ones(3,4).T])
        with self.assertRaises(ValueError):
            StreamAdamW([torch.ones(5)],storage="unrecognized")
        with self.assertRaises(ValueError):
            StreamAdamW([torch.ones(5)],lr=-.01)

class PartitionTests(unittest.TestCase):
    def test_partition(self):
        from wittdyn import partition_adamw
        torch.manual_seed(18)
        p = [torch.randn(n) for n in (6,16,24,384,1536)]
        q = [x.clone() for x in p]
        opt = torch.optim.AdamW(p)
        split = partition_adamw(q)
        self.assertEqual(sum(len(g["params"]) for g in split.param_groups),len(p))
        for g in split.param_groups:
            if g["fused"]:
                self.assertTrue(all(x.numel()%16==0 for x in g["params"]))
        for j in range(24):
            for x,y in zip(p,q):
                x.grad = y.grad = torch.randn_like(x)*.003
            for g in opt.param_groups+split.param_groups:
                g["lr"] = .001/(1+j*.2)
            opt.step()
            split.step()
            for x,y in zip(p,q):
                self.assertTrue(torch.equal(x,y))
                for k,v in opt.state[x].items():
                    self.assertTrue(torch.equal(v,split.state[y][k]))
