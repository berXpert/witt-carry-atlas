"""Check activation-weighted tree regression against independent references."""
import unittest

import torch
from witttree import TreeSVD
from witthier.activation import fit_active


class ActiveFitTest(unittest.TestCase):
    def setUp(self):
        self.rng = torch.Generator().manual_seed(35)

    def rand(self,m,n):
        return torch.randn(m,n,generator=self.rng,dtype=torch.double)

    def test_diagonal_whitening_changes_level(self):
        w = torch.zeros(8,8,dtype=torch.double)
        w[0,4],w[0,2] = 2.,1.
        d = torch.ones(8,dtype=torch.double)
        d[2] = 16.
        original = TreeSVD(w,4).project(1)
        active = fit_active(w,4,1,torch.diag(d))
        self.assertEqual(original.ranks,{2:1})
        self.assertEqual(active.ranks,{4:1})
        d = (d+.01*d.mean()).sqrt()
        optimal = TreeSVD(w*d,4).project(1)
        torch.testing.assert_close(active.matrix()*d,optimal.matrix())

    def test_leaf_regression_zero_budget(self):
        # An independent least-squares fit can absorb cross-group
        # correlations into free leaves, even with no sibling ranks.
        x,w = self.rand(9,16),self.rand(24,16)
        c = x.T@x
        fitted = fit_active(w,4,0,c,parts=3)
        self.assertEqual(fitted.ranks,{})
        augmented = torch.cat([x,torch.eye(16,dtype=x.dtype)*(.01*c.diag().mean()).sqrt()])
        output = (augmented@w.T).view(-1,3,4,2)
        for j in range(4):
            beta = torch.linalg.lstsq(augmented[:,4*j:4*j+4],
                                      output[:,:,j].reshape(len(augmented),6)).solution
            torch.testing.assert_close(beta.T,fitted.blocks[j].flatten(0,1))

    def test_covariance_weighted_error_is_monotone(self):
        for out,n,g,r,p in ((24,16,4,4,3),(32,16,8,2,1),(16,32,2,5,1)):
            x,w = self.rand(10,n),self.rand(out,n)
            c = x.T@x
            damped = c+.01*c.diag().mean()*torch.eye(n,dtype=torch.double)
            def error(proj):
                delta = w-proj.matrix().detach()
                return float(((delta@damped)*delta).sum())
            base = TreeSVD(w,g,parts=p).project(r)
            count = sum(v.numel() for v in base.parameters())
            previous = error(base)
            for sweeps in range(5):
                fit = fit_active(w,g,r,c,parts=p,sweeps=sweeps)
                self.assertEqual(count,sum(v.numel() for v in fit.parameters()))
                self.assertLessEqual(error(fit),previous+1e-9)
                previous = error(fit)
            self.assertLess(previous,error(base))
            torch.testing.assert_close(fit(x),x@fit.matrix().T)
            fit(x).square().mean().backward()
            self.assertTrue(all(torch.isfinite(v.grad).all() for v in fit.parameters()))

    def test_identity_singular_dtype_and_rng(self):
        x,w = self.rand(3,16),self.rand(12,16)
        state = torch.random.get_rng_state()
        reference = TreeSVD(w,4,parts=3).project(3)
        for c in (torch.eye(16),torch.zeros(16,16)):
            fit = fit_active(w,4,3,c,parts=3)
            torch.testing.assert_close(fit.matrix(),reference.matrix())
        c = x.T@x
        fitted = fit_active(w,4,3,c,parts=3)
        scaled = fit_active(w,4,3,7*c,parts=3)
        torch.testing.assert_close(fitted.matrix(),scaled.matrix())
        single = fit_active(w.float(),4,3,c,parts=3)
        self.assertEqual(single.matrix().dtype,torch.float32)
        self.assertTrue(torch.equal(state,torch.random.get_rng_state()))

    def test_bad_inputs(self):
        w = self.rand(8,8)
        for c in (torch.eye(7),self.rand(8,8),-torch.eye(8),torch.ones(8),
                  torch.full((8,8),float("nan")),torch.eye(8).int()):
            with self.assertRaises(ValueError):
                fit_active(w,4,1,c)
        for kw in (dict(ridge=0),dict(sweeps=-1),dict(ridge=float("nan"))):
            with self.assertRaises(ValueError):
                fit_active(w,4,1,torch.eye(8),**kw)


if __name__=="__main__":
    unittest.main()
