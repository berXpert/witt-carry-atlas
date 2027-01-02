"""Independent dense rank and singular value checks."""
from fractions import Fraction
from itertools import product
import unittest

import numpy as np

from examples.chapter import table
from wittbasis import from_table, partner_rank


def by_elimination(f):
    """Small exact reference over Q."""
    n = len(f)
    pivots = {}
    for i in range(n):
        row = [Fraction(int(f[i*j % n])) for j in range(n)]
        for j in range(n):
            if row[j] == 0:
                continue
            if j not in pivots:
                pivots[j] = [v/row[j] for v in row]
                break
            row = [v-row[j]*w for v,w in zip(row,pivots[j])]
    return len(pivots)


class RankTests(unittest.TestCase):
    def test_binary_filters(self):
        for n in (3,9):
            for tail in product((0,1),repeat=n-1):
                f = (0,)+tail
                self.assertEqual(partner_rank(f),by_elimination(f))
        rng = np.random.default_rng(43)
        for _ in range(12):
            f = rng.integers(-7,8,27)
            f[0] = 0
            self.assertEqual(partner_rank(f),by_elimination(f))
        with self.assertRaises(ValueError):
            partner_rank([1,0,1])
        with self.assertRaises(ValueError):
            partner_rank([0]*12)

    def test_actual(self):
        for n,rank,extra in [(81,80,{}),(243,237,{1:1,2:4}),(729,728,{}),
                             (2187,2179,{1:1,2:6}),(6561,6560,{})]:
            f = table(n)
            self.assertEqual(partner_rank(f,details=True), (rank,extra))
            s = from_table(f).singular_values()
            self.assertEqual(len(s),n)
            self.assertEqual((s > n*s[0]*np.finfo(float).eps).sum(),rank)
            if n <= 243:
                a = f[np.outer(np.arange(n),np.arange(n)) % n].astype(float)
                np.testing.assert_allclose(s, np.linalg.svd(a,compute_uv=False),atol=1e-10)


if __name__ == "__main__":
    unittest.main()
