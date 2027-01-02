"""Independent dense checks for the residual-correction routines."""
import unittest

import torch

from wittalgebra.iterative import pcg, refine


class IterativeTests(unittest.TestCase):
    def setUp(self):
        g = torch.Generator().manual_seed(35)
        w = torch.randn(40,12,generator=g,dtype=torch.float64)
        self.a = w @ w.T + 2*torch.eye(40,dtype=w.dtype)
        self.b = torch.randn(40,generator=g,dtype=w.dtype)

    def test_preconditioner_accuracy_and_counts(self):
        a, b = self.a, self.b
        plain = pcg(a.mv,b,rtol=1e-11,maxiter=80)
        calls = [0,0]
        def apply(x):
            calls[0] += 1
            return a @ x
        def solve(x):
            calls[1] += 1
            return torch.linalg.solve(a+.01*torch.eye(len(a),dtype=b.dtype),x)
        start = torch.ones_like(b)
        result = pcg(apply,b,preconditioner=solve,x0=start,rtol=1e-11)
        self.assertEqual(calls,[result.products,result.inverses])
        self.assertLess(result.iterations,plain.iterations)
        self.assertTrue(plain.converged and result.converged)
        self.assertAlmostEqual(result.relative_residual,float((a@result.x-b).norm()/b.norm()))
        torch.testing.assert_close(result.x,torch.linalg.solve(a,b))
        torch.testing.assert_close(start,torch.ones_like(b))

    def test_nonsymmetric_refinement(self):
        a = self.a.triu()
        def apply(x):
            return a @ x
        def solve(x):
            return .99*torch.linalg.solve(a,x)
        result = refine(apply,self.b,solve,rtol=1e-9)
        self.assertEqual((result.iterations,result.products,result.inverses),(5,5,5))
        self.assertTrue(result.converged)
        torch.testing.assert_close(result.x,torch.linalg.solve(a,self.b))

    def test_fit_can_be_corrected(self):
        from wittalgebra import factorize
        from wittprobe import peel
        n = 256
        d = torch.arange(n,dtype=torch.float64)
        a = torch.exp(-((d[:,None]-d[None,:])/20).square()) + .01*torch.eye(n,dtype=d.dtype)
        op = lambda x:x@a.T
        fitted = peel(op,n,leaf=16,symmetric=True,rtol=1e-7)
        inverse = factorize(fitted)
        b = torch.randn(n,dtype=d.dtype,generator=torch.Generator().manual_seed(35))
        base = float((op(inverse.solve(b))-b).norm()/b.norm())
        self.assertGreater(base,1e-9)
        for result in (refine(op,b,inverse.solve),pcg(op,b,preconditioner=inverse.solve)):
            self.assertTrue(result.converged)
            self.assertLess(result.relative_residual,1e-9)
            torch.testing.assert_close(result.x,torch.linalg.solve(a,b),rtol=1e-7,atol=1e-7)

    def test_limit_and_initial_solution(self):
        b = torch.ones(3)
        for fun,args in [(pcg,()),(refine,(lambda x:x,))]:
            result = fun(lambda x:x,b,*args,x0=b)
            self.assertEqual((result.products,result.iterations,result.converged),(1,0,True))
            zero = fun(lambda x:x,b*0,*args)
            self.assertEqual((zero.products,zero.relative_residual,zero.converged),(0,0,True))
            self.assertFalse(fun(lambda x:x,b,*args,maxiter=0).converged)
        stalled = pcg(self.a.mv,self.b,maxiter=1)
        self.assertEqual((stalled.products,stalled.iterations,stalled.converged),(2,1,False))
        self.assertFalse(refine(lambda x:x,b,lambda x:-x,maxiter=3).converged)

    def test_catches_invalid_operator(self):
        b = self.b
        with self.assertRaisesRegex(ArithmeticError,"operator"):
            pcg(lambda x:-x,b)
        with self.assertRaisesRegex(ArithmeticError,"preconditioner"):
            pcg(self.a.mv,b,preconditioner=lambda x:-x)
        with self.assertRaises(ArithmeticError):
            refine(self.a.mv,b,lambda x:x*float("nan"))
        for kw in (dict(rtol=-1),dict(maxiter=-2),dict(x0=b[:2]),dict(atol=float("inf"))):
            with self.assertRaises(ValueError):
                pcg(self.a.mv,b,**kw)
        with self.assertRaises(ValueError):
            pcg(lambda x:x[:-1],b)
        with self.assertRaises(ValueError):
            pcg(self.a.mv,b[None])


if __name__ == "__main__":
    unittest.main()
