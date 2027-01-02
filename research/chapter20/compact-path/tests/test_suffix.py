from copy import deepcopy
from importlib.util import find_spec
import unittest
import torch
from torch import nn
from wittalgebra.observe import IOProjection
from wittstep import suffix_logits
from wittstep.suffix import _Rows,_AddBias


class ReductionTests(unittest.TestCase):
    def test_grad(self):
        def rand(*shape):
            return torch.randn(*shape,dtype=torch.double,requires_grad=True)
        x,w,b = rand(2,3,4),rand(2,4),rand(2)
        for args in ((x,w,b,7),(x,w,None,7),(x.detach(),w,b,7)):
            self.assertTrue(torch.autograd.gradcheck(_Rows.apply,args))
        self.assertTrue(torch.autograd.gradcheck(_AddBias.apply,(rand(2,3,2),b,7)))

    def test_invalid(self):
        for span in (-1,0,4):
            with self.assertRaises(ValueError):
                suffix_logits(None,torch.zeros(2,3),span)
        with self.assertRaises(ValueError):
            suffix_logits(None,torch.zeros(2,3),2,stable="guess")


@unittest.skipUnless(find_spec("nanochat"),"optional upstream nanochat")
class SuffixTests(unittest.TestCase):
    def setUp(self):
        from nanochat.gpt import GPT,GPTConfig
        torch.manual_seed(58)
        cfg = GPTConfig(sequence_len=16,vocab_size=128,n_layer=3,n_head=2,
                        n_kv_head=2,n_embd=64,window_pattern="L")
        self.m = GPT(cfg,pad_vocab_size_to=1)
        self.m.init_weights()
        with torch.no_grad():
            for b in self.m.transformer.h:
                b.attn.c_proj.weight.normal_(std=.05)
                b.mlp.c_proj.weight.normal_(std=.05)
        self.x = torch.randint(0,128,(2,11))

    def check(self):
        for span in (1,6,11):
            other = deepcopy(self.m)
            original = list(other.named_modules())
            a = self.m(self.x)[:,-span:]
            b = suffix_logits(other,self.x,span)
            self.assertEqual(original,list(other.named_modules()))
            torch.testing.assert_close(a,b)
            ga,gb = (torch.autograd.grad(z.square().sum(),list(m.parameters()))
                     for z,m in [(a,self.m),(b,other)])
            torch.testing.assert_close(ga,gb,rtol=1e-4,atol=1e-6)
            with torch.no_grad():
                torch.testing.assert_close(a,suffix_logits(self.m,self.x,span))

    def test_dense(self):
        self.check()

    def test_factors(self):
        f = self.m.transformer.h[-1]
        f.attn.c_proj = IOProjection(.02*torch.randn(8,64),.02*torch.randn(64,8),torch.zeros(64))
        f.mlp.c_fc = IOProjection(None,.01*torch.randn(256,64),torch.zeros(256))
        self.check()

    def test_restore(self):
        class Unsupported(nn.Linear):
            pass
        self.m.lm_head = Unsupported(64,128)
        before = list(self.m.named_modules())
        with self.assertRaises(TypeError):
            suffix_logits(self.m,self.x,5)
        self.assertEqual(before,list(self.m.named_modules()))
