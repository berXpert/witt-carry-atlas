"""Test signs, non-nested cycles, adapters, guards and scalar query budgets."""
import unittest
from fractions import Fraction
from math import gcd
from types import SimpleNamespace

import numpy as np

from examples.chapter import partner, table
from wittbasis import Levels, discover, from_table, probe
from wittbasis.cycles import Layout


def structured(p, sign, rng):
    layout = Layout(p)
    a = np.empty((len(p),len(p)))
    for x in layout.cycles:
        for y in layout.cycles:
            g = gcd(len(x),len(y))
            h = rng.standard_normal(g)
            ix = (np.arange(len(x))[:,None]-sign*np.arange(len(y))) % g
            a[np.ix_(x,y)] = h[ix]
    return a, layout.encode(lambda i,j:a[i,j], sign, "test", "verified")


class PlanTests(unittest.TestCase):
    def check(self, plan, a):
        n = len(a)
        x = np.arange(n)/n
        np.testing.assert_allclose(plan.to_dense(), a, atol=1e-11)
        np.testing.assert_allclose(plan.T.to_dense(), a.T, atol=1e-11)
        np.testing.assert_allclose(plan @ x, a @ x, atol=1e-10)
        batch = np.stack([x, x[::-1], x*x], axis=1).astype(np.float32)
        np.testing.assert_allclose(plan @ batch, a @ batch, atol=1e-10)
        np.testing.assert_allclose(plan @ (1j*x), a @ (1j*x), atol=1e-10)
        np.testing.assert_allclose(plan.from_basis(plan.to_basis(x)),x,atol=1e-12)
        for i,j in [(0,0),(n-1,0),(1,n-2)]:
            self.assertAlmostEqual(plan[i,j],a[i,j])
        with self.assertRaises(IndexError):
            plan[-1,0]
        with self.assertRaises(ValueError):
            plan.to_dense(limit=3)

    def test_mixed_signs(self):
        rng = np.random.default_rng(35)
        p = np.concatenate([np.roll(x,1) for x in np.split(np.arange(32),[1,6,12,20])])
        labels = rng.permutation(len(p))
        p = labels[p][np.argsort(labels)]
        for s in [1,-1]:
            a, u = structured(p,s,rng)
            self.check(u,a)
            for t in [1,-1]:
                b, v = structured(p,t,rng)
                self.check(u @ v, a @ b)
                self.check(u.T @ v, a.T @ b)
                self.assertEqual((u @ v).sign,s*t)
            for exponent in (0,1,2,3,6):
                np.testing.assert_allclose((u**exponent).to_dense(),
                                           np.linalg.matrix_power(a,exponent), atol=1e-8)

    def test_chapter(self):
        for m in (4,5,6):
            n = 3**m
            a = partner(n)
            p = discover(a)
            self.assertEqual(p.sign,-1)
            self.assertEqual(p.slots,2*n-1)
            self.assertEqual(sum(k**3*v for k,v in p.widths.items()), (11*n-9)//2-3*m)
            self.check(p,a)
            q = discover(a @ a.T)
            self.assertEqual(q.sign,1)
            np.testing.assert_allclose(q.data, (p @ p.T).data, atol=1e-9)
            np.testing.assert_allclose(from_table(table(n)).data,p.data)
            self.assertEqual(probe(lambda i,j:a[i,j],n,seed=35).plan.slots,2*n-1)
        self.assertIsNone(discover(partner(81,ordinary=True)))

    def test_shuffle(self):
        for n in [31,48,85]:
            rng = np.random.default_rng(n)
            ids = rng.permutation(n)
            for s in [1,-1]:
                a = rng.standard_normal(n)[(ids[:,None]-s*ids)%n]
                op = discover(a)
                self.assertEqual(op.sign,s)
                self.check(op,a)
                self.check(op@op,a@a)

    def test_oracle(self):
        n = 243
        f = table(n)
        calls = []
        def entry(i,j):
            calls.append((i,j))
            return f[i*j % n]
        r = probe(entry,n,seed=35)
        self.assertEqual(len(calls),len(set(calls)))
        self.assertEqual(r.queries,len(calls))
        self.assertEqual(r.checked,512)
        self.assertEqual(r.plan.status,"sampled")
        self.assertEqual((r.plan @ r.plan).status,"sampled")
        self.assertEqual(len(calls),r.queries)
        defect = calls[-1]
        r = probe(lambda i,j: int(entry(i,j))+int((i,j)==defect),n,seed=35)
        self.assertIsNone(r.plan)
        self.assertEqual(r.witness[:2],defect)
        self.assertEqual(probe(entry,n,budget=500,checks=125,seed=35).reason,"budget")
        r = probe(lambda i,j:(i-j)%13,13,seed=35)
        self.assertEqual((r.plan.status,r.queries),("verified",169))
        self.assertIsNone(probe(lambda i,j:0,243,seed=35).plan)

    def test_invalid(self):
        self.assertIsNone(discover(np.random.default_rng(3).random((32,32))))
        with self.assertRaises(TypeError):
            discover(np.eye(9,dtype=complex))
        for a in [np.ones((2,3)),np.eye(9)*np.nan,np.ones((5,5),dtype=np.uint64)*2**60]:
            with self.assertRaises(ValueError):
                discover(a)
        with self.assertRaises(ValueError):
            from_table(np.arange(35))
        a = discover(partner(81))
        with self.assertRaises(ValueError):
            a @ discover(np.eye(81))
        with self.assertRaises(ValueError):
            a @ np.zeros(5)
        with self.assertRaises(ValueError):
            a**-1

    def test_adapters(self):
        n = 81
        v = list(range(n))
        for name,s in (("sum",-1),("difference",1)):
            a = SimpleNamespace(kind=name,shape=(n,n))
            class Wrap:
                kind = name
                shape = a.shape
                def __getitem__(self,p):
                    return (p[0]-s*p[1]) % n
            q = discover(SimpleNamespace(rule=Wrap(),status="sampled"))
            self.assertEqual(q.status,"sampled")
            x = np.arange(n)
            np.testing.assert_allclose(q @ v, ((x[:,None]-s*x)%n) @ v, atol=1e-9)
        self.assertIsNone(discover(SimpleNamespace(kind="unknown")))

    def test_levels(self):
        h = SimpleNamespace(coefficients=[1,-3,5,8],depth=3,modulus=None)
        plan = discover(h)
        x = np.arange(27)
        a = sum(c*(x[:,None]//3**(3-k)==x//3**(3-k)) for k,c in enumerate(h.coefficients))
        np.testing.assert_array_equal(plan @ x,a @ x)
        np.testing.assert_array_equal((plan @ plan) @ x,a @ a @ x)
        np.testing.assert_array_equal((plan**-1) @ (plan @ x), x)
        self.assertEqual(sum(plan.multiplicities),27)
        self.assertEqual(sum(x*y for x,y in zip(plan.spectrum,plan.multiplicities)),np.trace(a))
        h.modulus = 3
        with self.assertRaises(ValueError):
            discover(h)
        d = Levels.from_coefficients([Fraction(1,2)]*101)
        self.assertEqual(sum(d.multiplicities),3**100)
        self.assertEqual((d @ (d**-1))[0,0],1)
        self.assertEqual((d @ (d**-1))[0,1],0)


if __name__ == "__main__":
    unittest.main()
