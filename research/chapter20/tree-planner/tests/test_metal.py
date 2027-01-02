"""Metal fast paths are optional. CPU-only tests do not import nanochat."""
from importlib.util import find_spec
from unittest import TestCase,skipUnless
from unittest.mock import patch

import torch
from torch import nn
from torch.nn import functional as F
from wittalgebra.observe import IOProjection
from wittplan.metal import _PackedBlock, _norm, metal_available, prepare_nanochat


def make_block(gate,fit):
    block = nn.Module()
    a = block.attn = nn.Module()
    a.n_head = a.n_kv_head = 4
    a.n_embd,a.head_dim = 96,24
    a.ve_gate_channels = 12
    a.ve_gate = nn.Linear(12,4,bias=False) if gate else None
    for key,r in zip(("c_q","c_k","c_v"),(3,17,22)):
        if fit:
            layer = IOProjection(torch.randn(r,96)*.1,torch.randn(96,r)*.2,torch.randn(96)*.1)
        else:
            layer = nn.Linear(96,96,bias=False)
        setattr(a,key,layer)
    a.c_proj = nn.Linear(96,96)
    block.mlp = nn.Module()
    block.mlp.c_fc = nn.Linear(96,384)
    block.mlp.c_proj = nn.Linear(384,96)
    return block


def reference(block,x,ve,cs):
    b,t,w = x.shape
    source = F.rms_norm(x,(w,))
    a = block.attn
    def rotate(layer):
        projected = layer(source).view(b,t,a.n_head,a.head_dim)
        u,v = projected.chunk(2,dim=-1)
        out = torch.cat((u*cs[0]+v*cs[1],v*cs[0]-u*cs[1]),-1)
        return 1.2*F.rms_norm(out,(a.head_dim,))
    q,k = rotate(a.c_q),rotate(a.c_k)
    v = a.c_v(source).view_as(q)
    if ve is not None:
        gate = a.ve_gate(source[:,:,:12]).sigmoid()*3
        v = v+gate[...,None]*ve.view_as(v)
    result = F.scaled_dot_product_attention(q.transpose(1,2),k.transpose(1,2),
                                            v.transpose(1,2),is_causal=True)
    y = x+a.c_proj(result.transpose(1,2).reshape_as(x))
    active = block.mlp.c_fc(F.rms_norm(y,(w,))).relu().square()
    return y+block.mlp.c_proj(active)


class TestMetal(TestCase):
    def setUp(self):
        torch.manual_seed(83)

    def test_plain_cpu_and_fallback(self):
        model = nn.Linear(4,5)
        with patch("wittplan.metal.metal_available",return_value=False):
            copied = prepare_nanochat(model)
        self.assertEqual(copied.execution,"cpu")
        x = torch.randn(4,4)
        torch.testing.assert_close(copied(x),model(x))
        self.assertTrue(model.training)
        self.assertTrue(model.weight.requires_grad)
        self.assertFalse(copied.training)
        self.assertFalse(copied.weight.requires_grad)
        self.assertNotEqual(copied.weight.data_ptr(),model.weight.data_ptr())
        with self.assertRaises(ValueError):
            prepare_nanochat(model,backend="bogus")

    def test_qkv_packed_order(self):
        block = make_block(True,True)
        a = block.attn
        f = _PackedBlock(block)
        x = torch.randn(3,9,96)
        rows = F.linear(x,f.down).split((*f.ranks,4),-1)
        offset = 0
        for part,layer in enumerate((a.c_q,a.c_k,a.c_v)):
            r = f.ranks[part]
            torch.testing.assert_close(rows[part]@f.up[offset:offset+r]+f.up[offset+r],layer(x))
            offset += r+1
        torch.testing.assert_close(rows[-1],a.ve_gate(x[...,:12]))

    @skipUnless(metal_available(),"requires Metal")
    @torch.no_grad()
    def test_fused_block(self):
        for gate in (True,False):
            for fit in (True,False):
                block = make_block(gate,fit)
                from copy import deepcopy
                f = _PackedBlock(deepcopy(block)).eval().to("mps")
                for batch,t in ((1,7),(4,63),(1,64)):
                    # Exercise non-contiguous inputs and padded value embeddings.
                    x = torch.randn(batch,t,192)[...,::2]
                    ve = torch.randn_like(x) if gate else None
                    angle = torch.randn(1,t,1,12)
                    cs = angle.cos(),angle.sin()
                    expected = reference(block,x,ve,cs)
                    args = x.to("mps"),ve.to("mps") if gate else None,tuple(k.to("mps") for k in cs)
                    got = f(*args,(64,0),None)
                    torch.testing.assert_close(got.cpu(),expected,atol=3e-5,rtol=1e-5)
                with self.assertRaises(ValueError):
                    f(*args,(4,0),None)
                with self.assertRaises(ValueError):
                    f(*args,(64,0),object())

    @skipUnless(metal_available(),"requires Metal")
    @torch.no_grad()
    def test_small_norm(self):
        for scale in (0.,1e-7,1.):
            x = torch.randn(5,3,192)*scale
            y = _norm(x.to("mps")).cpu()
            torch.testing.assert_close(y,F.rms_norm(x,(192,)),atol=2e-6,rtol=1e-5)

    @skipUnless(metal_available() and find_spec("nanochat") is not None,"requires pinned nanochat and MPS")
    @torch.no_grad()
    def test_upstream_output_and_guards(self):
        from nanochat.gpt import GPT,GPTConfig
        m = GPT(GPTConfig(sequence_len=64,vocab_size=65,n_layer=2,n_embd=96,
                          n_head=4,n_kv_head=4,window_pattern="L"),pad_vocab_size_to=1)
        m.init_weights()
        for block in m.transformer.h:
            block.attn.c_proj.weight.normal_(std=.05)
            block.mlp.c_proj.weight.normal_(std=.03)
        m.smear_lambda.fill_(.7)
        m.eval()
        ids = torch.randint(65,(3,17))
        for backend in ("auto","prefill"):
            packed = prepare_nanochat(m,backend=backend)
            self.assertIn(packed.execution,("metal","prefill"))
            torch.testing.assert_close(packed(ids.to("mps")).cpu(),m(ids),atol=1e-5,rtol=1e-5)
        with self.assertRaises(ValueError):
            packed(torch.zeros(1,65,dtype=torch.long,device="mps"))
        with torch.autocast("mps",dtype=torch.float16),self.assertRaises(RuntimeError):
            packed(ids.to("mps"))
        m.transformer.h[0].attn.n_kv_head = 1
        self.assertEqual(prepare_nanochat(m).execution,"cpu")
        with self.assertRaises(ValueError):
            prepare_nanochat(m,backend="metal")
