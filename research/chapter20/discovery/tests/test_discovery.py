"""Public discovery API, validation protocol and exact multiplication checks."""
from random import Random
import unittest

import numpy as np

from examples.chapter import partner, slopes
from wittdiscover import discover
from wittdiscover.partial import fit


def dense(op):
    n = op.shape[0]
    return np.array([[op[i,j] for j in range(n)] for i in range(n)], dtype=object)


class DiscoveryTests(unittest.TestCase):
    def check(self, a, kind):
        n = len(a)
        report = discover(a, seed=35)
        self.assertEqual(report.status, "exact", report)
        self.assertEqual(report.queries, n*n)
        self.assertEqual(report.error_bound(), 0)
        m = report.model
        self.assertEqual(m.kind, kind)
        self.assertLess(m.slots, n*n)
        np.testing.assert_array_equal(dense(m.T), a.T)
        x = np.arange(n, dtype=object)*2**75
        np.testing.assert_array_equal(m @ x, a @ x)
        np.testing.assert_array_equal(m.T @ x, a.T @ x)
        with self.assertRaises(IndexError):
            m[-1,0]
        return m

    def test_chapter(self):
        a = partner()
        m = self.check(a, "modular-product")
        h = self.check(a @ a.T, "unit-orbit")
        self.assertEqual((m @ m.T).rule.values, h.rule.values)
        self.assertEqual(len(h.rule.values), 85)
        self.check(partner(ordinary=True), "integer-product")
        self.assertEqual(discover(partner(ordinary=True, gram=True), seed=35).status, "rejected")

    def test_orbit_products(self):
        n = 27
        i,j = np.indices((n,n))
        a = (i*j % n)**2 + 1
        b = ((i*j % n) + 2)**3
        p = self.check(a, "modular-product")
        q = self.check(b, "modular-product")
        r = self.check(a @ b, "unit-orbit")
        self.assertFalse(r.rule.symmetric)
        for op, ref in [(p @ q, a @ b), (p @ r, a @ a @ b), (r.T @ q, (a @ b).T @ b),
                        (r @ r.T, (a @ b) @ (a @ b).T)]:
            self.assertEqual(op.kind, "unit-orbit")
            np.testing.assert_array_equal(dense(op), ref)
            np.testing.assert_array_equal(dense(op.T), ref.T)

    def test_exact_large_orbit_coefficients(self):
        i,j = np.indices((27,27))
        a = (i*j % 27).astype(object) * 2**95
        b = (i*j % 27).astype(object) - 11
        m = self.check(a, "modular-product")
        q = self.check(b, "modular-product")
        for op, ref in [(m @ q, a @ b), (m @ m, a @ a)]:
            np.testing.assert_array_equal(dense(op), ref)
            self.assertTrue(all(type(v) is int for v in op.rule.values.values()))

    def test_shifts_and_low_rank(self):
        n = 23
        i,j = np.indices((n,n))
        a, b = (i+j) % n, ((i-j) % n)**2
        l, r = self.check(a, "sum"), self.check(b, "difference")
        for m,x in [(l,a),(r,b)]:
            for z,y in [(l,a),(r,b)]:
                np.testing.assert_array_equal(dense(m @ z), x @ y)
        rng = np.random.default_rng(35)
        x = rng.integers(-10,10,(n,3)) @ rng.integers(-10,10,(3,n))
        h = self.check(x, "low-rank")
        self.assertEqual(h.slots, 6*n)
        np.testing.assert_array_equal(dense(h @ l), x @ a)
        self.assertEqual((h @ l).kind, "chain")
        self.assertEqual(discover(rng.integers(-10,10,(n,n)), seed=35).status, "rejected")
        z = self.check(np.full((n,n), 7), "constant")
        self.assertEqual((z @ z)[0,1], n*49)

    def test_digital(self):
        scores = [4, -2, 8, 3, 11]
        order = [2, 0, 3, 1]
        def entry(i, j):
            for t,p in enumerate(order):
                if i//3**p%3 != j//3**p%3:
                    return scores[t]
            return scores[-1]
        a = np.array([[entry(i,j) for j in range(81)] for i in range(81)])
        m = self.check(a, "digital")
        self.assertEqual(m.rule.order, tuple(order))
        np.testing.assert_array_equal(dense(m @ m), a @ a)
        self.assertEqual((m @ m).slots, m.slots)

    def test_disjoint_leaf_sets(self):
        # Missing leaves, one-sided branches, ties and different multiplicities.
        for seed in range(30):
            rng = Random(seed)
            n = rng.randrange(10,40)
            a = [rng.randrange(3**6) for _ in range(n)]
            b = [rng.randrange(3**6) for _ in range(n)]
            def entry(i,j):
                return sum(a[i]//3**k == b[j]//3**k for k in range(7))
            t = fit(n, entry)
            want = np.array([[entry(i,j) for j in range(n)] for i in range(n)])
            np.testing.assert_array_equal(dense(t), want)
            np.testing.assert_array_equal(t @ list(range(n)), want @ np.arange(n))

    def test_orientation_and_joint_masses(self):
        a = slopes(length=4, depth=4, opposite=True)
        self.assertNotEqual(set(a.rows), set(a.cols))
        s = slopes(length=4, depth=4)
        m, z = discover(a, seed=35).model, discover(s, seed=35).model
        self.assertEqual((m.kind,z.kind), ("cross-tree","tree"))
        x = np.arange(256, dtype=np.int64) - 17
        for l, r in [(m,m), (m,m.T), (m,z), (z,z)]:
            p = l @ r
            self.assertEqual(p.kind, "tree-product")
            np.testing.assert_array_equal(p @ x, l @ (r @ x))
            for i, j in [(0,0), (32,58), (1,219)]:
                want = sum(l[i,k]*r[k,j] for k in range(256))
                self.assertEqual(p[i,j], want)
                self.assertEqual(p.T[j,i], want)

    def test_validation_and_budget(self):
        n = 127
        probes = []
        def source(i,j):
            probes.append((i,j))
            return (i+j) % n
        opts = dict(n=n, verify="sample", budget=1000, checks=200, seed=58)
        r = discover(source, **opts)
        self.assertEqual(r.status, "sampled")
        self.assertEqual(r.checked, 200)
        self.assertEqual(len(set(probes)), len(probes))
        self.assertEqual(r.queries, len(probes))
        self.assertAlmostEqual((1-r.error_bound())**200, 0.05)
        self.assertEqual((r.model @ r.model).status, "sampled")
        self.assertEqual(r.queries, len(probes))  # no subsequent oracle calls
        bad = probes[-1]
        corrupted = lambda i,j: (i+j) % n + int((i,j)==bad)
        miss = discover(corrupted, **opts)
        self.assertEqual((miss.status, miss.checked, miss.witness[:2]), ("rejected", 200, bad))
        self.assertIsNone(miss.model)
        # One unseen altered cell is observationally indistinguishable.
        p = next((0,j) for j in range(n) if (0,j) not in probes)
        altered = lambda i,j: (i+j) % n + int((i,j)==p)
        sampled = discover(altered, **opts)
        self.assertNotEqual(sampled.model[p], altered(*p))
        self.assertEqual(discover(altered, n, seed=58).status, "rejected")
        with self.assertRaises(ValueError):
            discover(source, n, verify="full", budget=2000)
        self.assertEqual(discover(source, n, budget=100, checks=20).status, "budget")
        self.assertEqual(discover(source, n, budget=100).queries, 0)

    def test_reject_invalid_inputs(self):
        with self.assertRaises(TypeError):
            discover(np.zeros((16,16), dtype=float))
        with self.assertRaises(ValueError):
            discover(np.zeros((12,11), dtype=int))
        with self.assertRaises(ValueError):
            discover(lambda i,j: 1)
        with self.assertRaises(ValueError):
            discover(lambda i,j: 1, 100, verify="sometimes")
        with self.assertRaises(ValueError):
            discover(lambda i,j: 1, 100, checks=0)
        with self.assertRaises(ZeroDivisionError):
            discover(lambda i,j: 1//0, 30)


if __name__ == "__main__":
    unittest.main()
