"""Dense references assembled without the tree generator or fitting helpers."""
import unittest

import numpy as np
import torch

from wittalgebra.noisy import fit_noisy_ranked


def sample(n=128,b=8,seed=132):
    rng = np.random.default_rng(seed)
    a = np.zeros((n,n))
    for i in range(0,n,b):
        a[i:i+b,i:i+b] = rng.normal(size=(b,b))
    size = b
    ranks = {}
    while size<n:
        h = n//size
        ranks[h] = rng.integers(1,4,h)
        for j,r in enumerate(ranks[h]):
            v = rng.normal(size=(size,r))@rng.normal(size=(r,size))
            x,y = j*size,(j^1)*size
            a[x:x+size,y:y+size] = v
        size *= 2
    labels = rng.permutation(n)
    clean = a[labels][:,labels]
    return clean,clean+.001*rng.normal(size=a.shape),labels,ranks


class NoisyTest(unittest.TestCase):
    def test_recovery_and_single_read(self):
        clean,noisy,labels,ranks = sample()
        counts = np.zeros_like(clean)
        def read(i,j):
            np.add.at(counts,(i,j),1)
            return noisy[i,j]
        result = fit_noisy_ranked(read,128,max_rank=3,sigma=.001,dtype=torch.float64)
        self.assertEqual(counts.max(),1)
        self.assertEqual(int(counts.sum()),result.requests)
        self.assertGreater(int((counts==0).sum()),1000)
        for h,expected in ranks.items():
            ids = labels[result.order.numpy()].reshape(h,-1)//(128//h)
            self.assertTrue(np.all(ids==ids[:,:1]))
            np.testing.assert_array_equal(result.inferred[h],expected[ids[:,0]])
        pred = result(torch.eye(128,dtype=torch.float64)).T.detach().numpy()
        unseen = counts==0
        self.assertLess(np.linalg.norm((pred-clean)[unseen])/np.linalg.norm(clean[unseen]),.001)

    def test_pilot_estimate(self):
        clean,noisy,_,_ = sample()
        result = fit_noisy_ranked(lambda i,j:noisy[i,j],128,max_rank=3)
        self.assertLess(abs(result.noise_sigma/.001-1),.15)
        pred = result(torch.eye(128)).T.detach().numpy()
        self.assertLess(np.linalg.norm(pred-clean)/np.linalg.norm(clean),.001)
        with self.assertRaises(ValueError):
            fit_noisy_ranked(lambda i,j:np.zeros(np.broadcast_shapes(i.shape,j.shape)),128)

    def test_gradient_and_compact(self):
        _,noisy,_,_ = sample()
        state = torch.get_rng_state()
        model = fit_noisy_ranked(lambda i,j:noisy[i,j],128,max_rank=3,sigma=.001)
        torch.testing.assert_close(state,torch.get_rng_state())
        x = torch.randn(2,3,128,requires_grad=True)
        compact = model.compact()
        torch.testing.assert_close(model(x),compact(x))
        compact(x).square().mean().backward()
        self.assertTrue(torch.isfinite(x.grad).all())
        for p in compact.parameters():
            self.assertTrue(torch.isfinite(p.grad).all())

    def test_large_leaf(self):
        clean,noisy,_,_ = sample(n=128,b=32)
        model = fit_noisy_ranked(lambda i,j:noisy[i,j],128,leaf=32,probes=24,
                                 sigma=.001,max_rank=3)
        pred = model(torch.eye(128)).T.detach().numpy()
        self.assertLess(np.linalg.norm(pred-clean)/np.linalg.norm(clean),.001)

    def test_rejections(self):
        read = lambda i,j:np.zeros(np.broadcast_shapes(i.shape,j.shape))
        for extras in (dict(sigma=-1),dict(sigma=0),dict(sigma=.01,probes=2),
                       dict(sigma=.1,max_rank=5),dict(sigma=np.nan),dict(sigma=.1,leaf=6)):
            with self.assertRaises(ValueError):
                fit_noisy_ranked(read,128,**extras)
        with self.assertRaises(ValueError):
            fit_noisy_ranked(lambda i,j:read(i,j)*np.nan,128,sigma=.01)
        with self.assertRaises(ValueError):
            fit_noisy_ranked(lambda i,j:np.ones(1),128,sigma=.01)
        a = np.random.default_rng(12).normal(size=(128,128))
        with self.assertRaisesRegex(ValueError,"no supported"):
            fit_noisy_ranked(lambda i,j:a[i,j],128,sigma=.01,trials=2)


if __name__=="__main__":
    unittest.main()
