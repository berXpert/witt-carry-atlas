"""Cyclic symmetries inferred from real entries, with no basis supplied."""
from pathlib import Path
import unittest
from unittest.mock import patch

import numpy as np

from wittbasis import symmetry


class SymmetryTests(unittest.TestCase):
    def check(self, a, expected, count=None):
        found = symmetry.find(a)
        self.assertIsNotNone(found)
        p, sign, label = found
        n = len(a)
        np.testing.assert_array_equal(np.sort(p), np.arange(n))
        self.assertFalse(np.array_equal(p, np.arange(n)))
        self.assertEqual(sign, expected)
        q = p if sign == 1 else np.argsort(p)
        np.testing.assert_array_equal(a[p][:,q], a)
        if count is not None:
            self.assertEqual(symmetry._cost(p), count)
        self.assertIsInstance(label, str)
        return p, label

    def test_chapter_partner_and_gram(self):
        path = Path(__file__).resolve().parents[2] / "data" / "81.csv"
        a = np.loadtxt(path, dtype=np.int64, delimiter=",")
        for t, sign in ((a, -1), (a @ a.T, 1)):
            p, _ = self.check(t, sign, 161)
            np.testing.assert_array_equal(p, 2*np.arange(81) % 81)
        other = np.loadtxt(path.with_name("7000.csv"), dtype=np.int64, delimiter=",")
        self.assertIsNone(symmetry.find(other))

    def test_modular_and_affine(self):
        for n in (9, 27, 81, 243, 729):
            ids = np.arange(n)
            a = np.outer(ids, ids) % n
            p, _ = self.check(a, -1, 2*n-1)
            np.testing.assert_array_equal(p, 2*ids % n)
        # A hidden full cycle constructed with an affine step differing from 1.
        n = 128
        rank = np.empty(n, dtype=np.intp)
        j = 0
        for i in range(n):
            rank[j] = i
            j = (5*j+1) % n
        a = (rank[:,None]-rank) % n
        p, label = self.check(a, 1, n)
        self.assertTrue(label.startswith("affine("))

    def test_circulants_both_signs(self):
        n = 127
        ids = np.arange(n)
        shuffled = np.random.default_rng(58).permutation(n)
        for sign in (1, -1):
            for coords in (ids, shuffled):
                a = (coords[:,None]-sign*coords) % n
                for t in (a, np.minimum(a, n-a)):
                    p, label = self.check(t / 8, sign, n)
                    if coords is ids:
                        self.assertEqual(label, "shift")
                    else:
                        step = (coords[p]-coords) % n
                        self.assertEqual(len(set(step)), 1)
                        self.assertNotEqual(step[0], 0)

    def test_unknown_edge_orderings(self):
        for n in (23, 54, 60, 81, 125, 128, 240):
            for seed in range(8):
                rng = np.random.default_rng(seed)
                coords, lut = rng.permutation(n), rng.permutation(n)
                for sign in (1, -1):
                    a = (coords[:,None]-sign*coords) % n
                    self.check(lut[a], sign, n)
                    self.check(lut[np.minimum(a, n-a)], sign, n)

    def test_negatives_and_entire_validation(self):
        rng = np.random.default_rng(35)
        x = rng.random((89,89))
        # Generic data rejected before a full candidate scan.
        with patch.object(symmetry, "_verify", side_effect=AssertionError("full scan")):
            self.assertIsNone(symmetry.find(x))
        ids = np.arange(127)
        a = ((ids[:,None]-ids) % 127).astype(float)
        a[32,58] = np.nextafter(a[32,58], np.inf)
        with patch.object(symmetry, "_verify", wraps=symmetry._verify) as verify:
            self.assertIsNone(symmetry.find(a))
            self.assertGreater(verify.call_count, 0)
        self.assertIsNone(symmetry.find(np.full((4,4), np.inf)))
        self.assertIsNone(symmetry.find(np.ones((1,1))))
        with self.assertRaises(ValueError):
            symmetry.find(np.zeros((10,12)))
        with self.assertRaises(TypeError):
            symmetry.find(np.eye(3, dtype=complex))

    def test_tiled_and_noncontiguous(self):
        n = 73
        p = np.random.default_rng(35).permutation(n)
        a = (p[:,None]-p) % n
        with patch.object(symmetry, "_TILE", 2*n):
            i = np.arange(n)
            self.check((i[:,None]+i) % n, -1, n)
            self.check((i[:,None]-i) % n, 1, n)
            self.check(a.T, 1, n)
            self.check(np.minimum(a,n-a)[::-1,::-1], 1, n)


if __name__ == "__main__":
    unittest.main()
