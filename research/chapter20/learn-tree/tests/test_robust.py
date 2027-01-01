"""Noisy entry probes, fixed budget and reconstruction without the planted order."""
import unittest

import numpy as np
import torch

from witthier.robust import discover_noisy,fit_noisy


class NoisyTest(unittest.TestCase):
    def test_hidden_tree(self):
        rng = np.random.default_rng(710)
        a = rng.standard_normal((128,128))
        for d in (8,16,32,64):
            for j in range(128//d):
                i,k = j*d,(j^1)*d
                a[i:i+d,k:k+d] = np.outer(rng.standard_normal(d),rng.standard_normal(d))
        labels = rng.permutation(128)
        clean = a[np.ix_(labels,labels)]
        eps = rng.standard_normal(clean.shape)
        noisy = clean+.01*np.linalg.norm(clean)/np.linalg.norm(eps)*eps
        calls = []
        def entry(i,j):
            z = noisy[i,j]
            calls.append(z.size)
            return z
        model = fit_noisy(entry,128,dtype=torch.float64)
        self.assertEqual(sum(calls),128*(8+4*42))
        p = model.order.numpy()
        for h in (2,4,8,16):
            members = labels[p].reshape(h,-1)//(128//h)
            self.assertTrue((members==members[:,:1]).all())
        x = torch.from_numpy(rng.standard_normal((3,128)))
        target = x@torch.from_numpy(clean.T)
        self.assertLess(float((target-model(x)).detach().norm()/target.norm()),.02)
        exact = fit_noisy(lambda i,j:clean[i,j],128,order=p,dtype=torch.float64)
        torch.testing.assert_close(exact(x),target)
        model(x).sum().backward()
        self.assertTrue(all(v.grad is not None for v in model.parameters()))

    def test_invalid_oracle_and_settings(self):
        with self.assertRaises(ValueError):
            discover_noisy(lambda i,j:0,16,leaf=4)
        with self.assertRaises(ValueError):
            discover_noisy(lambda i,j:i*0+j*np.nan,16)
        with self.assertRaises(ValueError):
            fit_noisy(lambda i,j:0,32,samples=9)
        with self.assertRaises(ValueError):
            fit_noisy(lambda i,j:0,32,order=np.zeros(32,dtype=int))


if __name__=="__main__":
    unittest.main()
