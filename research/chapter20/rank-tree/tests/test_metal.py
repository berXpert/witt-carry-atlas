"""Real GPU checks. Discovery on hosts without a Metal compiler is safe."""
import unittest

import torch
from torch.nn import functional as F

from witttree.metal import available, pack
from witttree.projection import TreeProjection


@unittest.skipUnless(available(),"Apple MPS shader compiler unavailable")
class MetalTest(unittest.TestCase):
    @torch.no_grad()
    def check_projection(self,i,o,g,ranks,parts,bias):
        torch.manual_seed(35)
        proj = TreeProjection(i,o,g,ranks,parts=parts,bias=bias)
        for edge in proj.edges.values():
            edge.up.uniform_(-.35,.35)
        if bias:
            proj.bias.normal_()
        dense = proj.matrix()
        packed = pack(proj)
        self.assertEqual(packed.ranks,proj.ranks)
        self.assertEqual(list(packed.parameters()),[])
        self.assertEqual(sum(b.numel() for b in packed.buffers()),
                         sum(p.numel() for p in proj.parameters()))
        for batch in ((),(0,),(3,),(2,2),(8,),(2,12)):
            for start,end in [(0,parts),(0,1),(parts-1,parts),(parts//2,parts)]:
                with self.subTest(batch=batch,start=start,end=end):
                    x = torch.randn(*batch,i*2).to("mps")
                    # Exercise noncontiguous tensors and a contiguous view
                    # starting at a nonzero offset in a GPU allocation.
                    x = x[...,1::2] if batch else x[i:]
                    cpu = x.cpu()
                    actual = packed(x,start,end).cpu()
                    select = slice(start*o,end*o)
                    expected = F.linear(cpu,dense[select],proj.bias[select] if bias else None)
                    torch.testing.assert_close(actual,expected,atol=1e-5,rtol=1e-5)
                    torch.testing.assert_close(actual,proj(cpu,start,end),atol=1e-5,rtol=1e-5)

    def test_scalar_global_sibling_and_skipped_levels(self):
        self.check_projection(72,48,8,{1:3,2:6,8:4},3,True)
        self.check_projection(24,12,4,{},1,False)

    def test_tiled_rectangular_split_and_bias(self):
        self.check_projection(96,192,4,{2:8,4:8},3,True)
        self.check_projection(128,64,8,{1:8,4:8,8:8},1,False)
        self.check_projection(32,16,2,{},1,True)

    @torch.no_grad()
    def test_snapshot_from_mps(self):
        proj = TreeProjection(32,16,2,{2:8}).to("mps")
        packed = pack(proj)
        x = torch.randn(8,32).to("mps")
        expected = proj(x).cpu()
        proj.blocks.zero_()
        torch.testing.assert_close(packed(x).cpu(),expected,atol=1e-5,rtol=1e-5)

    @torch.no_grad()
    def test_optional_padding(self):
        proj = TreeProjection(96,96,4,{1:5,2:10,4:3},parts=3,bias=True)
        for edge in proj.edges.values():
            edge.up.uniform_(-.5,.5)
        padded = pack(proj,pad_ranks=True)
        self.assertEqual(padded.ranks,proj.ranks)
        self.assertEqual(padded.scratch,8+2*16+4*8)
        self.assertTrue(padded.aligned)
        for n in (1,32):
            x = torch.randn(n,96)
            torch.testing.assert_close(padded(x.to("mps"),1).cpu(),proj(x,1),atol=1e-5,rtol=1e-5)

    def test_contract(self):
        proj = TreeProjection(8,4,2,{2:1})
        op = pack(proj)
        with self.assertRaises(TypeError):
            pack(proj.half())
        with self.assertRaises(TypeError):
            op(torch.zeros(8))
        x = torch.zeros(8,device="mps")
        with self.assertRaises(TypeError):
            op(x.half())
        with self.assertRaises(ValueError):
            op(x[:-1])
        with self.assertRaises(ValueError):
            op(x,1,2)
        with self.assertRaises(RuntimeError):
            op.train()(x)
        with self.assertRaises(RuntimeError):
            op.eval()(x.requires_grad_())


if __name__=="__main__":
    unittest.main()
