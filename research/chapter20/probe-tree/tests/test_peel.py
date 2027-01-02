import io
import unittest

import torch

from wittprobe.peel import Peeled,peel


def make_matrix(sym):
    # Independent dense fixture with asymmetric directions, zeros and
    # mixed ranks. Always use source-child indexing.
    n = 96
    w = torch.randn(n,n,dtype=torch.float64)
    ranks = {2:(4,2),4:(3,0,1,4),8:(0,3,2,1,5,2,3,0)}
    truth = {}
    for h,seq in ranks.items():
        b = n//h
        for i,r in enumerate(seq):
            j = i^1
            w[j*b:j*b+b,i*b:i*b+b] = (torch.randn(b,r,dtype=w.dtype) @
                                       torch.randn(r,b,dtype=w.dtype))
        truth[h] = tuple(seq[i-i%2] if sym else seq[i] for i in range(h))
    if sym:
        w = w.tril()+w.tril(-1).T
    return w,truth


class ProductTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(81)
        torch.set_num_threads(1)

    def test_mixed_rank_and_direction(self):
        for symmetric in [False,True]:
            w,ranks = make_matrix(symmetric)
            counts = [0,0]
            def oracle(d):
                def observe(x):
                    counts[d] += len(x)
                    return x@(w if d else w.T)
                return observe
            model = peel(oracle(0),len(w),leaf=12,symmetric=symmetric,
                         adjoint=None if symmetric else oracle(1),max_error=1e-10)
            self.assertEqual(model.ranks,ranks)
            self.assertEqual(counts,[model.report["forward"],model.report["adjoint"]])
            self.assertEqual(counts[1]==0,symmetric)
            self.assertEqual(model.report["forward"],model.report["fit_forward"]+4)
            x = torch.eye(len(w),dtype=w.dtype)
            padded = model.to_projection()
            self.assertEqual(padded.ranks,{h:max(seq) for h,seq in ranks.items()})
            torch.testing.assert_close(padded(x),w.T,atol=1e-11,rtol=1e-11)
            torch.testing.assert_close(model(x),w.T,atol=1e-11,rtol=1e-11)
            torch.testing.assert_close(model(x,transpose=True),w,atol=1e-11,rtol=1e-11)

    def test_gradients_and_round_trip(self):
        for symmetric in [True,False]:
            w,_ = make_matrix(symmetric)
            model = peel(lambda x:x@w.T,len(w),leaf=12,symmetric=symmetric,
                         adjoint=None if symmetric else lambda x:x@w)
            x = torch.randn(3,2,len(w),dtype=w.dtype).transpose(0,1).requires_grad_()
            v = torch.randn_like(x)
            (model(x)*v).sum().backward()
            torch.testing.assert_close(x.grad,v@w)
            for t in model.parameters():
                self.assertTrue(torch.isfinite(t.grad).all())
            self.assertEqual(model(x[:0]).shape,x[:0].shape)
            data = io.BytesIO()
            model.save(data)
            data.seek(0)
            loaded = Peeled.load(data)
            self.assertEqual(loaded.report,model.report)
            self.assertEqual(loaded.ranks,model.ranks)
            torch.testing.assert_close(model(x[0,0]),loaded(x[0,0]),atol=0,rtol=0)
            if symmetric:
                torch.optim.SGD(model.parameters(),lr=.001).step()
                matrix = model(torch.eye(len(w),dtype=w.dtype))
                torch.testing.assert_close(matrix,matrix.T)

    def test_zero_and_float(self):
        for dtype in [torch.float32,torch.float64]:
            m = peel(torch.zeros_like,32,symmetric=True,dtype=dtype,max_error=0.)
            self.assertEqual(m.report["relative_error"],0.)
            self.assertEqual(sum(sum(v) for v in m.ranks.values()),0)
            self.assertEqual(m.to_projection().ranks,{})
            w,ranks = make_matrix(True)
            w = w.to(dtype=dtype)
            m = peel(lambda x:x@w,96,12,symmetric=True,dtype=dtype,max_error=2e-5)
            self.assertEqual(m.ranks,ranks)

    def test_failure_boundaries(self):
        w,_ = make_matrix(False)
        with self.assertRaisesRegex(ValueError,"held-out"):
            peel(lambda x:x@w.T,len(w),leaf=12,symmetric=True,max_error=1e-6)
        w,_ = make_matrix(True)
        m = peel(lambda x:x@w,len(w),leaf=12,symmetric=True,max_rank=1)
        self.assertGreater(m.report["relative_error"],.01)
        self.assertTrue(any(d["over_cap"] for d in m.report["directions"]))
        with self.assertRaisesRegex(ValueError,"held-out"):
            peel(lambda x:x@w,len(w),leaf=12,symmetric=True,max_rank=1,max_error=.01)

    def test_validation(self):
        ident = lambda x:x
        with self.assertRaises(ValueError):
            peel(ident,32)
        for kwargs in (dict(adjoint=ident),dict(max_rank=0),dict(oversample=0),
                       dict(verify=0,max_error=.01),dict(dtype=torch.float16),
                       dict(leaf=3),dict(rtol=-1),dict(atol=float("nan"))):
            with self.assertRaises(ValueError):
                peel(ident,32,symmetric=True,**kwargs)
        for f in [lambda x:x[0],lambda x:x.float(),lambda x:x*float("inf")]:
            with self.assertRaises(ValueError):
                peel(f,32,symmetric=True)
        m = peel(ident,32,symmetric=True,verify=0)
        with self.assertRaises(ValueError):
            m(torch.zeros(8))
