"""Independent checks using explicit dense matrices and off-block spectra."""
import unittest

import numpy as np

from wittrank.fit import fit,error_floor


def planted(rng, m,n,g,r):
    diag = np.arange(m)[:,None]//(m//g) == np.arange(n)//(n//g)
    return (diag*rng.normal(size=(m,n)) + rng.normal(size=(m,r)) @
            rng.normal(size=(r,n)))


class FitTests(unittest.TestCase):
    def setUp(self):
        self.rng = np.random.default_rng(35)

    def test_exact_completion_rectangular(self):
        for g,m,n,r in [(3,15,18,2),(4,8,16,2),(6,24,12,3),(8,24,48,4)]:
            a = planted(self.rng,m,n,g,r)
            p = fit(a,g,r)
            self.assertEqual(p.method,"completion")
            self.assertEqual(p.parameters,m*n//g+(n+m)*r)
            self.assertFalse(p.up.flags.writeable or p.down.flags.writeable)
            self.assertLess(p.relative_error,1e-11)
            np.testing.assert_allclose(p.dense(),a,atol=1e-10)
            for x in [np.arange(n),np.eye(n)[:,::2],np.empty((n,0))]:
                np.testing.assert_allclose(p @ x,a @ x,atol=1e-9)

    def test_two_corner_optimum(self):
        a = self.rng.normal(size=(12,16))
        for r in (0,1,3,6,9):
            p = fit(a,2,r)
            sv = [np.linalg.svd(b,compute_uv=False) for b in (a[:6,8:],a[6:,:8])]
            opt = np.sqrt(sum((s[r:]**2).sum() for s in sv))/np.linalg.norm(a)
            self.assertAlmostEqual(p.relative_error,opt)
            self.assertAlmostEqual(error_floor(a,2,r),opt)
            self.assertAlmostEqual(np.linalg.norm(a-p.dense())/np.linalg.norm(a),opt)

    def test_history_and_bounds(self):
        for g in (1,2,3,4,5,6,7,8,9):
            a = self.rng.normal(size=(4*g,3*g))
            # The certificate holds for any particular rank-two approximation.
            low = error_floor(a,g,2)
            p = fit(a,g,2,complete=False,max_iter=12)
            self.assertLessEqual(low,p.relative_error+1e-12)
            self.assertAlmostEqual(p.history[0],error_floor(a,g,0),places=12)
            self.assertTrue(np.all(np.diff(p.history)<=0))
            self.assertAlmostEqual(np.linalg.norm(a-p.dense())/np.linalg.norm(a),
                                   p.relative_error,places=12)
            if g > 1:
                self.assertLess(p.relative_error,p.history[0])

    def test_bases_and_products(self):
        q = np.linalg.qr(self.rng.normal(size=(4,4)))[0]
        t = np.linalg.qr(self.rng.normal(size=(2,2)))[0]
        w = np.kron(q,np.eye(3))
        u = np.kron(t,np.eye(8))
        for r,s in ((0,0),(1,0),(0,2),(2,2)):
            a = u @ planted(self.rng,16,12,4,r) @ w.T
            b = w @ planted(self.rng,12,12,4,s) @ w.T
            p = fit(a,4,r,q_out=t,q_in=q)
            z = fit(b,4,s,q_out=q,q_in=q)
            self.assertEqual(z.slots,z.parameters+q.size)
            self.assertLess(error_floor(a,4,r,q_out=t,q_in=q),1e-11)
            self.assertIsNone((p@z).relative_error)
            self.assertEqual((p@z).up.shape,(16,r+s))
            np.testing.assert_allclose((p@z).dense(),a @ b,atol=1e-9)
            x = self.rng.normal(size=(12,6))
            np.testing.assert_allclose((p@z) @ x,p @ (z @ x),atol=1e-9)
            with self.assertRaises(ValueError):
                p @ fit(b,4,2)

    def test_prior_common_basis(self):
        try:
            from wittcommon.local import discover
        except ModuleNotFoundError as exc:
            if exc.name != "wittcommon":
                raise
            self.skipTest("optional wittcommon absent")
        q = np.linalg.qr(self.rng.normal(size=(4,4)))[0]
        u = np.kron(q,np.eye(8))
        family = [u @ planted(self.rng,32,32,4,0) @ u.T for _ in range(2)]
        p = discover(family)
        self.assertEqual(p.widths,(8,)*4)
        a = u @ planted(self.rng,32,32,4,3) @ u.T
        z = fit(a,4,3,q_in=p,q_out=p)
        self.assertLess(z.relative_error,1e-11)
        np.testing.assert_allclose(z.dense(),a,atol=1e-10)

    def test_domain_and_scale(self):
        a = self.rng.normal(size=(24,16))
        for scale in (0.,1e-200,1e200):
            p = fit(scale*a,4,2)
            np.testing.assert_allclose(p.dense()/(scale or 1),
                fit(a if scale else 0*a,4,2).dense(),atol=1e-11)
        for bad in (a*1j,a[:0],a[:,0],a+np.inf,np.full(a.shape,2**60)):
            with self.assertRaises(ValueError):
                fit(bad,2,3)
        for g,r in ((0,0),(5,0),(4,-1),(4,17)):
            with self.assertRaises(ValueError):
                fit(a,g,r)
        for q in (np.ones((2,2)),np.eye(5),np.ones(2)):
            with self.assertRaises(ValueError):
                fit(a,2,3,q_in=q)
        with self.assertRaises(ValueError):
            fit(a,2,3) @ np.ones(10)

    def test_model_projection(self):
        import torch
        from wittrank import Config, LanguageModel
        from wittrank.fit import fit_model

        with torch.random.fork_rng(devices=[]), torch.no_grad():
            torch.manual_seed(35)
            cfg = Config(vocab=13,width=32,groups=(4,4,4,1,4),rank=2,context=8)
            model = LanguageModel(cfg).double().eval()
            for name,p in model.named_parameters():
                if name.endswith(".up") or name.endswith(".bias"):
                    p.normal_(std=.1)
            a = model.dense()
            b,plans = fit_model(a,cfg.groups,2,basis=model.rotation(),return_fits=True)
            self.assertEqual(len(plans),8)
            self.assertLess(max(p.relative_error for p in plans.values()),1e-10)
            ids = torch.randint(0,cfg.vocab,(4,8))
            torch.testing.assert_close(a(ids,ids),b(ids,ids),atol=1e-9,rtol=1e-9)
            fp = model.float()
            repacked = fit_model(fp.dense(),cfg.groups,2,basis=fp.rotation())
            torch.testing.assert_close(fp(ids,ids),repacked(ids,ids),atol=1e-4,rtol=1e-4)
            identity = fit_model(a,1,0)
            torch.testing.assert_close(a(ids,ids),identity(ids,ids))
            with self.assertRaises(ValueError):
                fit_model(a,4,2,basis=np.ones((4,4)))
