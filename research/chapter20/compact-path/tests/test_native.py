"""Integer backend compared with independent unblocked tensor arithmetic."""
from shutil import which
import platform
import unittest

import torch
from torch import nn
from torch.nn import functional as F

from wittalgebra.observe import IOProjection
from wittstep.native import backend,native_model,NativeProjection


def make(k,h,n):
    return IOProjection(torch.randn(h,k),torch.randn(n,h),torch.randn(n))


def quant(x,bits,*,weights=False):
    level = (1<<(bits-1))-1
    step = (x.abs().amax(-1,keepdim=True)/level).clamp_min(torch.finfo(x.dtype).tiny)
    v = x/step if weights else x*step.reciprocal()
    return v.round().clamp(-level,level).int(),step


def integer_reference(m,x,wbits,hbits):
    def apply(inp,w,b):
        a,s = quant(inp,b)
        q,t = quant(w,wbits,weights=True)
        # Use double for the integer reference to avoid platform-specific int GEMM.
        return (a.double()@q.double().T).float()*s*t.T
    return apply(apply(x,m.down,8),m.up,hbits)+m.bias


@unittest.skipUnless(which("c++") and platform.system() in ("Darwin","Linux"),
                     "optional macOS or Linux C++17 compiler")
class NativeChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        torch.set_num_threads(1)
        torch.manual_seed(197)

    def test_backend(self):
        self.assertIn(backend(),("arm64-dotprod","scalar"))
        self.assertEqual(backend(scalar=True),"scalar")

    def test_layout_tails_rows_and_zero(self):
        for k,h,n in ((3,1,7),(16,8,8),(31,17,13),(32,64,160),(384,96,384)):
            m = make(k,h,n)
            x = torch.randn(3,k,17).transpose(1,2)
            x[0,0].zero_()
            self.assertFalse(x.is_contiguous())
            for w in (4,8):
                for a in (4,8):
                    ref = integer_reference(m,x,w,a)
                    for scalar in (True,False):
                        compressed = NativeProjection(m,weight_bits=w,hidden_bits=a,scalar=scalar)
                        y = compressed(x)
                        torch.testing.assert_close(y,ref,atol=0,rtol=0)
                        torch.testing.assert_close(compressed(x[1,2]),y[1,2],atol=0,rtol=0)
                        self.assertTrue(torch.equal(y[0,0],m.bias))

    def test_independent_inference_clone(self):
        m = nn.Sequential(make(32,16,8),nn.ReLU(),make(8,16,32))
        fast = native_model(m,weight_bits=4)
        self.assertTrue(m.training)
        self.assertEqual(fast[0].nbytes,(32+8)*16//2+(16+8+8)*4)
        x = torch.randn(7,32)
        y = fast(x)
        with torch.no_grad():
            m[0].up.zero_()
        self.assertTrue(torch.equal(fast(x),y))
        another = native_model(m,weight_bits=4)
        another.load_state_dict(fast.state_dict())
        self.assertTrue(torch.equal(another(x),y))

    def test_rejects_invalid_inference(self):
        m = make(16,16,16)
        fast = NativeProjection(m)
        for x in (torch.randn(0,16),torch.randn(15),torch.randn(16).double(),
                  torch.full((16,),float("nan")),torch.full((16,),float("inf"))):
            with self.assertRaises(ValueError):
                fast(x)
        with self.assertRaises(RuntimeError):
            fast(torch.randn(16,requires_grad=True))
        with self.assertRaises(ValueError):
            NativeProjection(m,hidden_bits=3)
        with self.assertRaises(ValueError):
            fast.half()(torch.randn(16))
        with self.assertRaises(ValueError):
            native_model(nn.Linear(3,4))
        with self.assertRaises(ValueError):
            NativeProjection(m.double())

    def test_mixed_plan(self):
        from wittstep.native import mixed_native_model
        x = torch.randn(5,32)
        model = nn.Sequential(make(32,16,32),make(32,16,32)).eval()
        chosen,r = mixed_native_model(model,lambda m:m(x))
        self.assertEqual(sum(item.nbytes for item in chosen),r["packed_bytes"])
        self.assertLessEqual(r["packed_bytes"],r["budget"])
        e = r["errors"]
        self.assertAlmostEqual(r["loss"],min(e["0"][a]+e["1"][b]
                                              for a,b in ((4,4),(4,8),(8,4))))
        self.assertTrue(torch.isfinite(chosen(x)).all())
        with self.assertRaises(ValueError):
            mixed_native_model(model,lambda m:m(x),budget=1)
        with self.assertRaises(ValueError):
            mixed_native_model(model,lambda m:m[0](x))
