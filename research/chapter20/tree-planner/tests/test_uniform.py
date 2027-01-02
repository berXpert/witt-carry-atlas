from unittest import TestCase

import torch
from wittplan import discover_uniform, compile_chain

D = torch.float64


def uniform_dense(n,b):
    """Signed interaction constants, arbitrary nonsymmetric dense leaves."""
    m = torch.zeros(n,n,dtype=D)
    rng = torch.Generator().manual_seed(2027)
    h = n//2
    while h>=b:
        for j in range(0,n,h*2):
            x = torch.rand((),generator=rng,dtype=D)-.5
            m[j:j+h,j+h:j+2*h] = x
            m[j+h:j+2*h,j:j+h] = x
        h //= 2
    for j in range(0,n,b):
        m[j:j+b,j:j+b] = torch.randn(b,b,dtype=D,generator=rng)
    p = torch.randperm(n,generator=rng)
    return m[p][:,p]


class UniformTests(TestCase):
    def test_random_order_and_probe_count(self):
        for n,b in ((32,1),(32,4),(16,8),(96,3)):
            m = uniform_dense(n,b)
            counts = []
            def query(x):
                counts.append(len(x))
                return x@m.T
            u,stats = discover_uniform(query,n,leaf=b,dtype=D,checks=3)
            self.assertEqual(sum(counts),stats.probes)
            self.assertEqual(counts,[1]*stats.depth+[b,3])
            self.assertEqual(u.nbytes,8*(n+n*b+n//b-1))
            x = torch.randn(3,5,n,dtype=D).transpose(0,1)
            for op in (u,u.tree()):
                torch.testing.assert_close(op(x),x@m.T,rtol=1e-11,atol=1e-11)
            with self.assertRaises(ValueError):
                u(x.float())

    def test_identifiability(self):
        for bad in (lambda x:x,lambda x:x.float(),lambda x:x*float("nan"),
                    lambda x:x[:,:1],lambda x:torch.randn_like(x)):
            with self.assertRaises(ValueError):
                discover_uniform(bad,64)
        for kwargs in (dict(leaf=6),dict(checks=0),dict(split_tol=-1),dict(dtype=torch.int64)):
            with self.assertRaises(ValueError):
                discover_uniform(lambda x:x,64,**kwargs)

    def test_corrupt_validation(self):
        m = uniform_dense(64,8)
        def bad(x):
            return x@m.T + (1 if len(x)==5 else 0)
        with self.assertRaisesRegex(ValueError,"held-out"):
            discover_uniform(bad,64)

    def test_direct_compile(self):
        m = uniform_dense(64,1)*.1
        u,stats = discover_uniform(lambda x:x@m.T,64,leaf=1)
        c = compile_chain([u,u],repeat=2,max_rank=1,closure=False,max_error=None)
        self.assertEqual(c.basis.ranks,(1,)*6)
        # A tight gate rejects the same non-invariant local actions.
        with self.assertRaisesRegex(ValueError,"lost"):
            compile_chain([u,u],max_rank=1)
