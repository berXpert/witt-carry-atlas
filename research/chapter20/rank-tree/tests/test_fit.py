"""Checks against independent dense slicing and exhaustive schedule search."""
from itertools import product
import unittest

import torch

from witttree.fit import TreeSVD, fit_projection


def exact_error(w, p, schedule):
    # Explicit singular tails for a given level profile. Rows within each
    # part have physical channel order, while SVD stacks all parts.
    n = w.shape[1]
    ans = 0.
    for h, r in schedule.items():
        for j in range(h):
            rows = [part.chunk(h,0)[j] for part in w.chunk(p,0)]
            corner = torch.cat(rows,0).chunk(h,1)[j^1]
            assert corner.shape == (w.shape[0]//h,n//h)
            ans += torch.linalg.svdvals(corner)[r:].square().sum().item()
    return ans**.5/w.norm().item()


class FitTests(unittest.TestCase):
    def setUp(self):
        self.gen = torch.Generator().manual_seed(35)

    def rand(self,*shape):
        return torch.randn(*shape,generator=self.gen,dtype=torch.float64)

    def test_joint_rank_optimum(self):
        for g,n,o,p in ((2,8,6,1),(4,12,8,1),(8,8,16,1),(8,8,8,3)):
            w = self.rand(p*o,n)
            profile = TreeSVD(w,g,parts=p)
            levels = [2**i for i in range(1,g.bit_length())]
            caps = [min(n,p*o)//h for h in levels]
            errors = []
            for allocation in product(*(range(cap+1) for cap in caps)):
                e = exact_error(w,p,dict(zip(levels,allocation)))
                errors.append((sum(allocation),e))
            self.assertEqual(profile.capacity,sum(caps))
            for budget in range(sum(caps)+1):
                layer = profile.project(budget)
                error = min(e for k,e in errors if k<=budget)
                self.assertAlmostEqual(error,profile.relative_error(budget),places=12)
                self.assertAlmostEqual(error,((layer.matrix()-w).norm()/w.norm()).item(),places=12)
                self.assertEqual(profile.ranks(budget),layer.ranks)
                self.assertEqual(sum(x.numel() for x in layer.parameters()),w.numel()//g+budget*(n+p*o))

    def test_qkv_order_and_parts(self):
        w = self.rand(3*24,16).T.contiguous().T.requires_grad_()
        layer = fit_projection(w,8,100,parts=3)
        torch.testing.assert_close(layer.matrix(),w)
        x = self.rand(2,7,16)
        for j,k in ((0,3),(0,1),(1,3)):
            torch.testing.assert_close(layer(x,j,k),x@w[24*j:24*k].T)
        layer(x).sum().backward()
        self.assertIsNone(w.grad)
        self.assertTrue(all(p.grad is not None for p in layer.parameters()))

    def test_local_and_global_examples(self):
        # One active singular direction per child on every leaf pair.
        fine = torch.zeros((16,16),dtype=torch.double)
        for j in range(8):
            fine[j*2,(j^1)*2] = 1.
        layer = fit_projection(fine,8,1)
        self.assertEqual(layer.ranks,{8:1})
        torch.testing.assert_close(layer.matrix(),fine)
        # A common global factor touches all three dyadic levels.
        global_map = torch.ones_like(fine)
        q = TreeSVD(global_map,8)
        self.assertGreater(q.relative_error(2),.1)
        self.assertEqual(q.ranks(3),{2:1,4:1,8:1})
        torch.testing.assert_close(q.project(3).matrix(),global_map)

    def test_scale_budget_dtype_and_random_state(self):
        base = self.rand(24,16)
        for s in (0.,1e-180,1.,1e180):
            profile = TreeSVD(base*s,4)
            fitted = profile.project(3)
            ref = ((fitted.matrix()/(s or 1.)-base).norm()/base.norm()).item() if s else 0.
            self.assertAlmostEqual(profile.relative_error(3),ref,places=12)
        rng = torch.get_rng_state()
        q = TreeSVD(base.float(),4)
        z = q.project({4:3,2:1})
        self.assertTrue(torch.equal(torch.get_rng_state(),rng))
        self.assertEqual(z.matrix().dtype,torch.float32)
        self.assertEqual(z.ranks,{2:1,4:3})
        self.assertEqual(q.ranks(0),{})
        self.assertEqual(q.ranks(999),{2:8,4:4})

    def test_ties_and_two_group_fit(self):
        from wittrank import fit

        w = self.rand(24,16)
        old = fit(w.numpy(),2,3)
        layer = fit_projection(w,2,3)
        torch.testing.assert_close(layer.matrix(),torch.from_numpy(old.dense()))
        tied = torch.zeros(16,16,dtype=torch.double)
        tied[0,8] = tied[0,4] = tied[1,9] = 1.
        q = TreeSVD(tied,4)
        self.assertEqual(q.ranks(2),{2:2})
        self.assertEqual(q.ranks(3),{2:2,4:1})

    def test_invalid_arguments(self):
        w = self.rand(16,16)
        for invalid in (w+float("nan"),w*float("inf"),w.to(torch.int32),w.to(torch.complex128),
                        w[:0],w[0],w[:,:15]):
            with self.assertRaises(ValueError):
                TreeSVD(invalid,4)
        for bad in (1,0,3,32,2.5,True):
            with self.assertRaises(ValueError):
                TreeSVD(w,bad)
        with self.assertRaises(ValueError):
            TreeSVD(w,4,parts=3)
        for schedule in (-1,1.5,True,{4:5},{1:1},{8:1},{2:-1}):
            with self.assertRaises(ValueError):
                fit_projection(w,4,schedule)


if __name__=="__main__":
    unittest.main()
