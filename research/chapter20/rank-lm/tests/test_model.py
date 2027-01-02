"""Dense equivalence, causal masking, held-out protocol and independent gradients."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import torch
from torch.nn import functional as F

from wittrank import Config, LanguageModel, Projection, calibrate
from wittrank.compress import target_ranks
from examples.remove import remove
from examples.train import configuration


class ModelTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(35)
        self.a = torch.randint(13,(3,8))
        self.b = torch.randint(13,(3,8))
        self.cfg = Config(13,8,32,4,(8,4,4,8,2),(0,0,6,0,6))

    def hybrid(self):
        m = LanguageModel(self.cfg).double()
        with torch.no_grad():
            for n,p in m.named_parameters():
                if n.endswith(".up") or n.endswith(".bias"):
                    p.normal_(std=.1)
        return m.prepare()

    def test_projection_and_gradients(self):
        p = Projection(12,24,4,3,parts=3,bias=True).double()
        with torch.no_grad():
            p.up.normal_()
        x = torch.randn(2,5,12,dtype=torch.double,requires_grad=True)
        for i,j in [(0,3),(0,1),(1,3)]:
            rows = slice(24*i,24*j)
            ref = F.linear(x,p.matrix()[rows],p.bias[rows])
            y = p(x,i,j)
            torch.testing.assert_close(y,ref)
            args = [x,*p.parameters()]
            for a,b in zip(torch.autograd.grad(y.square().sum(),args),
                           torch.autograd.grad(ref.square().sum(),args)):
                torch.testing.assert_close(a,b)
        with self.assertRaises(ValueError):
            p(x,2,1)

    def test_dense_and_cache(self):
        m = self.hybrid()
        for net in (m,m.dense()):
            a,b = self.a,self.b
            expected = m(a,b)
            torch.testing.assert_close(net(a,b),expected)
            c = b.clone()
            c[:,4:] = (c[:,4:]+1)%13
            torch.testing.assert_close(net(a,c)[:,:4],expected[:,:4])
            q = net.rotation()
            memory = net.encode(a,q)
            cache = ({},{})
            for i in range(8):
                y = net.decode(b[:,i:i+1],memory,q,cache,i)
                torch.testing.assert_close(y,expected[:,i:i+1])
                self.assertEqual(cache[0]["kv"][0].shape[2],i+1)
                self.assertEqual(cache[1]["kv"][0].shape[2],8)
            ids = a[:,-1:]
            for _ in range(8):
                ids = torch.cat((ids,net(a,ids)[:,-1].argmax(-1,keepdim=True)),1)
            torch.testing.assert_close(ids[:,1:],net.generate(a))

    def test_prior_library(self):
        try:
            import wittcommon
        except ModuleNotFoundError as e:
            if e.name!="wittcommon":
                raise
            self.skipTest("previous companion absent")
        m = self.hybrid()
        old = m.to_wittcommon()
        torch.testing.assert_close(old(self.a,self.b),m(self.a,self.b))

    def test_checkpoint_and_training(self):
        m = self.hybrid()
        with TemporaryDirectory() as d:
            path = Path(d)/"test.pt"
            m.save(path,"abcdefghijklm")
            restored,alphabet = LanguageModel.load(path)
            self.assertEqual(alphabet,"abcdefghijklm")
            self.assertEqual(restored.config,self.cfg)
            torch.testing.assert_close(m(self.a,self.b),restored(self.a,self.b))
            m.train()
            self.assertIsNone(m.fixed)
            m(self.a,self.b).square().mean().backward()
            for p in m.parameters():
                self.assertTrue(torch.isfinite(p.grad).all())
                self.assertGreater(p.grad.norm().item(),0.)

    def test_ablation_and_init(self):
        m = self.hybrid()
        drop = remove(m,[2],True)
        for field in ("qkv","out"):
            p = getattr(m.layers[2],field)
            keep = getattr(drop.layers[2],field)
            mask = torch.arange(p.o)[:,None]//p.bo == torch.arange(p.i)[None,:]//p.bi
            torch.testing.assert_close(keep.matrix(),p.matrix()*mask.repeat(p.parts,1))
        torch.manual_seed(41)
        m = LanguageModel(Config(13,8,32,4,(4,)*5,rank=0))
        torch.manual_seed(41)
        n = LanguageModel(Config(13,8,32,4,(4,)*5,rank=6))
        torch.testing.assert_close(m(self.a,self.b),n(self.a,self.b),rtol=0,atol=0)

    def test_allocation_and_repacking(self):
        data = self
        class ValidOnly:
            def batches(self,split):
                data.assertEqual(split,"valid")
                yield data.a,data.b,data.a
        m = LanguageModel(Config(13,8,32)).train()
        ref = m(self.a,self.b).detach()
        plan = calibrate(m,ValidOnly(),budget=6)
        self.assertTrue(m.training)
        torch.testing.assert_close(m(self.a,self.b),ref)
        self.assertEqual(sum(plan.ranks),6)
        self.assertEqual(sum(32//g for g in plan.groups),40)
        model = plan.compress(m)
        self.assertEqual(model.config.groups,plan.groups)
        self.assertEqual(model.config.ranks,plan.ranks)
        self.assertEqual(model(self.a,self.b).shape,(3,8,13))
        self.assertEqual(target_ranks([{4:x} for x in (1,2,0,3,8)],5),(0,0,0,2,3))
        with self.assertRaises(ValueError):
            calibrate(m,ValidOnly(),budget=99)

    def test_matched_cost(self):
        layout = dict(groups=[8,4,4,8,2],penalties=[{"4":i} for i in range(5)])
        for name in ("wideblocks","joint8","budget8","r8"):
            m = LanguageModel(configuration(name,layout))
            self.assertEqual(sum(p.numel() for p in m.parameters()),89745)
        for name in ("block2","r16"):
            m = LanguageModel(configuration(name,layout))
            self.assertEqual(sum(p.numel() for p in m.parameters()),112785)
