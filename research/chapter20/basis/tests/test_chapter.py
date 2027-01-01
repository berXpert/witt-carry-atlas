"""Verify Chapter 20 inputs against both archives and the C++ census.

To reproduce the digests from research/chapter20, compile replay/census.cpp
with GMP (e.g. c++ -std=c++17 -O3 replay/census.cpp -lgmpxx -lgmp -o census).
For each width w in 4..8 run ./census 1 w. On its first row (-), read
alternating d,e. On the third row (1), read alternating D,E. Hash the
bytes of (d*E == e*D).astype(np.uint8) with SHA-256 in address order.
The C++ input side uses GMP limb packing and adaptive local cutoffs.
"""
from hashlib import sha256
from math import gcd
from pathlib import Path
import unittest

import numpy as np

from examples.chapter import action, partner, table


DATA = Path(__file__).resolve().parents[2] / "data"
CENSUS = {
    81: (40, "ee2e63b497b1f6f50d3b49b25f0d42b8b2bdd0da3b68351f4d8f29e2a11886db"),
    243: (142, "90a1bf1a1a57976760e4c9fdbcfabbcd074fbe9b91f7460a4c0880c7fb108849"),
    729: (483, "7c9d4e219d516c7397d5e9c0aac7454904dd7136503b648d87e5ae34f43a96d6"),
    2187: (1569, "0cea557e0e36720e670dcf212be810eb3dc4d1e0f3370b4caab59409a8e9b502"),
    6561: (5076, "6b0ea80fe9335d8b2338ce5cd55d90fd5b25ff4a4b0144c9ebc10036bf349a21"),
}


class ChapterControls(unittest.TestCase):
    def test_archive_and_ordinary_reconstruction(self):
        mod = partner(81)
        self.assertEqual(mod.dtype, np.float64)
        np.testing.assert_array_equal(mod, np.loadtxt(DATA/"81.csv", delimiter=","))
        # Compute the full ordinary test independently of 7000.csv. Choose
        # the smallest width >=4 holding all digits of the ordinary product.
        i,j = np.indices((81,81))
        p = i*j
        ordinary = np.empty_like(p)
        lower = 0
        for n in CENSUS:
            take = (lower <= p) & (p < n)
            ordinary[take] = table(n)[p[take]]
            lower = n
        ref = partner(81, ordinary=True)
        self.assertEqual(ref.dtype, np.float64)
        np.testing.assert_array_equal(ordinary, ref)
        self.assertTrue(np.any(ordinary != mod))

    def test_census_and_populations(self):
        for n, (ones, digest) in CENSUS.items():
            bits = table(n)
            self.assertEqual(bits.dtype, np.uint8)
            self.assertEqual(bits.shape, (n,))
            self.assertEqual(bits.sum(), ones)
            self.assertEqual(sha256(bits.tobytes()).hexdigest(), digest)
            # For fixed i, j -> i*j mod n visits every multiple of
            # gcd(i,n) that many times. Avoid a second dense array.
            d = 1
            counts = {}
            while d <= n:
                counts[d] = d*int(bits[::d].sum())
                d *= 3
            expected = [counts[gcd(i,n)] for i in range(n)]
            np.testing.assert_array_equal(action(n,np.ones(n)), expected)

    def test_signed_action(self):
        for n in (81,243,729,2187):
            v = np.random.default_rng(35).integers(-100,101,n)
            y = action(n,v)
            np.testing.assert_array_equal(partner(n) @ v, y)
            f = table(n)
            for i in (0,1,3,35,n-1):
                self.assertEqual(y[i], sum(int(v[j]) for j in range(n) if f[i*j % n]))

    def test_domains_and_isolation(self):
        b = table(81)
        b.fill(0)
        self.assertEqual(table(81).sum(), 40)
        with self.assertRaises(ValueError):
            partner(100)
        with self.assertRaises(ValueError):
            partner(243, ordinary=True)
        with self.assertRaises(ValueError):
            action(81, np.ones(80))


if __name__ == "__main__":
    unittest.main()
