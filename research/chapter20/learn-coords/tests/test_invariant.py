from unittest import TestCase

import torch
from wittlearn.invariant import fit_invariants,fit_shared_inputs


class SharedInvariantTests(TestCase):
    def setUp(self):
        self.g = torch.Generator().manual_seed(234)

    def rand(self,*shape):
        return torch.randn(*shape,dtype=torch.float64,generator=self.g)

    def test_hidden_nonsymmetric_blocks(self):
        q = torch.linalg.qr(self.rand(20,20))[0]
        w = torch.stack([q@torch.block_diag(*d)@q.T for d in self.rand(7,4,5,5)])
        model,err = fit_invariants(w,4,filter_steps=200,max_error=1e-6)
        self.assertLess(max(err),1e-6)
        self.assertEqual(model.nbytes,(400+7*4*25)*8)
        self.assertEqual(model(w.new_empty(0,20)).shape,(0,7,20))
        self.assertGreater((w[0]@w[1]-w[1]@w[0]).norm(),.1)
        torch.testing.assert_close(model.dense(),w,rtol=0,atol=1e-6)
        x = self.rand(3,2,20).transpose(0,1)
        torch.testing.assert_close(model(x),torch.stack([x@a.T for a in w],-2),rtol=1e-5,atol=1e-6)
        torch.testing.assert_close(model(x[0,0],2),w[2]@x[0,0])
        p = model.chain([2,0,1])
        torch.testing.assert_close(p(x,0),x@(w[2]@w[0]@w[1]).T,rtol=1e-5,atol=1e-5)

    def test_failed_fit_and_gate(self):
        w = self.rand(5,20,20)
        model,errors = fit_invariants(w,4,max_error=None)
        fresh = (w-model.dense()).norm(dim=(1,2))/w.norm(dim=(1,2))
        torch.testing.assert_close(fresh,torch.tensor(errors,dtype=fresh.dtype))
        with self.assertRaisesRegex(ValueError,"Frobenius"):
            fit_invariants(w,4)
        with self.assertRaises(ValueError):
            model.chain([])
        _,initial = fit_invariants(w,4,max_error=None,iterations=0)
        self.assertLessEqual((fresh*w.norm(dim=(1,2))).norm(),
                             (torch.tensor(initial)*w.norm(dim=(1,2))).norm())
        for kw in ({"groups":3},{"groups":2,"iterations":-1},{"groups":1,"max_error":-1}):
            with self.assertRaises(ValueError):
                fit_invariants(w,**kw)

    def test_edge_cases(self):
        w = torch.zeros(3,8,8)
        with self.assertRaises(ValueError):
            fit_invariants([],2)
        for n in (1,2,4):
            model,e = fit_invariants(w,n)
            self.assertEqual(e,(0.,)*3)
            torch.testing.assert_close(model.dense(),w)
        with self.assertRaises(ValueError):
            fit_invariants(self.rand(3,6,8),2)
        with self.assertRaises(ValueError):
            fit_invariants(w*float("inf"),2)
        w = self.rand(2,8,8)
        model,_ = fit_invariants(w,1)
        torch.testing.assert_close(model.dense(),w)

    def test_shared_factor_orientation_and_gradient(self):
        w = self.rand(3,5,4)@self.rand(4,10)
        model = fit_shared_inputs(w,4)
        self.assertEqual(model.nbytes,8*(3*5*4+4*10))
        torch.testing.assert_close(model.dense(),w)
        torch.testing.assert_close(model.up.norm(dim=(0,1)),model.down.norm(dim=1))
        x = self.rand(2,7,10).requires_grad_()
        torch.testing.assert_close(model(x),torch.stack([x@a.T for a in w],-2))
        torch.testing.assert_close(model(x,2),x@w[2].T)
        model(x).square().sum().backward()
        for v in (x,model.up,model.down):
            self.assertTrue(torch.isfinite(v.grad).all())

    def test_weighted_projection_matches_optimum(self):
        w = self.rand(3,5,9)
        x = self.rand(25,9)*torch.arange(1,10,dtype=torch.float64).square()
        r,ridge = 3,.02
        model = fit_shared_inputs(w,r,inputs=x,ridge=ridge)
        # Explicit augmented design gives an independent Eckart-Young lower bound.
        identity = torch.eye(9,dtype=w.dtype)
        augmented = torch.cat([x,identity*x.norm()*(ridge/9)**.5],dim=0)
        y = augmented@w.flatten(0,1).T
        optimum = torch.linalg.svdvals(y)[r:].norm()
        result = model(augmented).flatten(1)
        torch.testing.assert_close((result-y).norm(),optimum,atol=1e-8,rtol=1e-10)
        self.assertLess((result-y).norm(),(fit_shared_inputs(w,r)(augmented).flatten(1)-y).norm())
        for kw in (dict(rank=0),dict(rank=10),dict(rank=2,inputs=x[:,:8]),
                   dict(rank=2,inputs=x*0),dict(rank=2,ridge=0)):
            with self.assertRaises(ValueError):
                fit_shared_inputs(w,**kw)
