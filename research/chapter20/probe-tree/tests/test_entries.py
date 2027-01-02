"""Independent dense assembly and held-out checks for mixed directed ranks."""
import unittest

import numpy as np
import torch

from wittprobe.entries import fit_ranked


def planted(n,leaf,cap,seed):
    rng = np.random.default_rng(seed)
    w = np.zeros((n,n))
    t = n//2
    ranks = {}
    while t>=leaf:
        ranks[n//t] = rng.integers(1,cap+1,size=n//t)
        if n//t==2:
            ranks[n//t][:] = cap
        for j,r in enumerate(ranks[n//t]):
            dst,src = j*t,(j^1)*t
            w[dst:dst+t,src:src+t] = rng.normal(size=(t,r))@rng.normal(size=(r,t))
        t //= 2
    for j in range(0,n,leaf):
        w[j:j+leaf,j:j+leaf] = rng.normal(size=(leaf,leaf))
    labels = rng.permutation(n)
    return w[labels][:,labels],labels,ranks


class EntryTests(unittest.TestCase):
    def setUp(self):
        torch.set_num_threads(1)

    def test_hidden_ranks_levels_and_unseen_entries(self):
        w,labels,ranks = planted(512,8,4,58)
        seen = np.zeros_like(w,dtype=bool)
        queries = []
        def read(i,j):
            seen[i,j] = True
            queries.append(w[i,j].size)
            return w[i,j]
        model = fit_ranked(read,len(w),seed=73,dtype=torch.float64,rtol=1e-10)
        self.assertEqual(model.requests,sum(queries))
        self.assertLess(seen.sum(),w.size)
        order = labels[model.order.numpy()]
        for h,rr in ranks.items():
            real = order.reshape(h,-1)//(len(w)//h)
            self.assertTrue((real==real[:,:1]).all())
            np.testing.assert_array_equal(model.inferred[h],rr[real[:,0]])
        y = model(torch.eye(len(w),dtype=torch.double)).T
        torch.testing.assert_close(y,torch.tensor(w),atol=1e-9,rtol=1e-9)
        self.assertLess(np.abs(y.detach().numpy()-w)[~seen].max(),1e-9)

    def test_known_layout_high_rank(self):
        w,labels,ranks = planted(128,32,18,81)
        model = fit_ranked(lambda i,j:w[i,j],128,leaf=32,max_rank=20,
                           order=np.argsort(labels),dtype=torch.float64)
        for h,rr in ranks.items():
            np.testing.assert_array_equal(model.inferred[h],rr)
        x = torch.randn(4,128,dtype=torch.double)
        torch.testing.assert_close(model(x),x@torch.tensor(w).T)

    def test_gradients_and_input_order(self):
        w,_,_ = planted(64,8,3,35)
        model = fit_ranked(lambda i,j:w[i,j],64,max_rank=3)
        x = torch.randn(2,3,64,requires_grad=True)
        y = model(x)
        y.sum().backward()
        torch.testing.assert_close(y,x@torch.tensor(w,dtype=x.dtype).T,rtol=1e-5,atol=1e-5)
        expected = torch.tensor(w,dtype=x.dtype).sum(0).expand_as(x)
        torch.testing.assert_close(x.grad,expected,rtol=1e-5,atol=1e-5)
        self.assertTrue(all(t.grad is not None and torch.isfinite(t.grad).all()
                            for t in model.parameters()))

    def test_compact_ragged(self):
        w,_,_ = planted(128,8,4,58)
        model = fit_ranked(lambda i,j:w[i,j],128,dtype=torch.double)
        compact = model.compact()
        size = lambda m: sum(p.numel() for p in m.parameters())
        expected = 128*8+sum(2*(128//h)*int(r.sum()) for h,r in model.inferred.items())
        self.assertEqual(size(compact),expected)
        self.assertLess(size(compact),size(model))
        x = torch.randn(3,2,128,dtype=torch.double).transpose(0,1).requires_grad_()
        torch.testing.assert_close(compact(x),model(x))
        torch.testing.assert_close(compact(x[0,0]),model(x[0,0]))
        torch.testing.assert_close(compact(x[:0]),model(x[:0]))
        compact(x).sum().backward()
        torch.testing.assert_close(x.grad,torch.tensor(w).sum(0).expand_as(x))
        self.assertTrue(all(t.grad is not None for t in compact.parameters()))

    def test_unsupported_and_corrupt_inputs(self):
        w,_,_ = planted(64,8,4,35)
        for options in [dict(max_rank=3),dict(max_rank=8),dict(leaf=10),
                        dict(order=np.zeros(64)),dict(trials=0),dict(rtol=0)]:
            with self.assertRaises(ValueError):
                fit_ranked(lambda i,j:w[i,j],64,**options)
        for op in (lambda i,j:np.zeros(()),lambda i,j:w[i,j]*np.nan,
                   lambda i,j:np.eye(64)[i,j]):
            with self.assertRaises(ValueError):
                fit_ranked(op,64,trials=3)


if __name__=="__main__":
    unittest.main()
