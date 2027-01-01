"""Independent Chapter 20 reference checks for the discovery controls."""
import itertools
from pathlib import Path
import runpy
import unittest

import numpy as np

from examples.chapter import partner, slopes


CHAPTER = Path(__file__).resolve().parents[2]


class ControlTests(unittest.TestCase):
    def test_archived_partner_checks(self):
        rank = runpy.run_path(str(CHAPTER / "check.py"))["rank"]
        for name, ordinary, expected_rank in [("81", False, 57), ("7000", True, 80)]:
            table = partner(ordinary=ordinary)
            saved = np.loadtxt(CHAPTER / "data" / (name+".csv"), delimiter=",", dtype=int)
            np.testing.assert_array_equal(table, saved)
            self.assertEqual(rank(table.tolist()), expected_rank)
            np.testing.assert_array_equal(partner(ordinary=ordinary, gram=True), saved @ saved.T)
        self.assertEqual(partner(ordinary=True)[35, [3, 15, 17, 25, 41, 46, 55, 56]].tolist(),
                         [0, 1, 1, 1, 0, 0, 0, 1])

    def test_large_modular_controls(self):
        for n, ones, total in [(81, 3132, 123984), (243, 32724, 4510728),
                               (729, 339714, 160355214)]:
            table = partner(n)
            gram = partner(n, gram=True)
            self.assertEqual(table.sum(), ones)
            self.assertEqual(gram.sum(), total)
            # Unit multiplication permutes a full set of residue partners.
            ids = np.arange(n)
            np.testing.assert_array_equal(gram, gram[np.ix_(2*ids % n, 2*ids % n)])
            for i in (0, 1, 35, n-1):
                np.testing.assert_array_equal(gram[i], table @ table[i])
        with self.assertRaises(ValueError):
            partner(243, ordinary=True)
        with self.assertRaises(ValueError):
            partner(100)

    def test_raw_word_matrices_against_projective_replay(self):
        advance = runpy.run_path(str(CHAPTER / "replay" / "reach.py"))["advance"]
        oriented = slopes(seed=None, opposite=True)
        for i, word in enumerate(itertools.product(range(4), repeat=5)):
            for reverse, keys in [(False, oriented.rows), (True, oriented.cols)]:
                state = (0,)*5
                for letter in reversed(word) if reverse else word:
                    state = advance(state, letter, reverse)
                expected = int("".join(map(str, state)), 3)
                self.assertEqual(keys[i], expected)
        self.assertEqual((len(set(oriented.rows)), len(set(oriented.cols))), (236, 215))
        order = np.random.default_rng(35).permutation(1024)
        shuffled = slopes(opposite=True)
        np.testing.assert_array_equal(shuffled.rows, oriented.rows[order])
        np.testing.assert_array_equal(shuffled.cols, oriented.cols[order])

    def test_graded_action(self):
        for opposite in (False, True):
            s = slopes(length=3, depth=4, opposite=opposite)
            dense = np.array([[s[i, j] for j in range(64)] for i in range(64)], dtype=object)
            v = [(-2)**(i+80) for i in range(64)]
            np.testing.assert_array_equal(s @ v, dense @ v)
            self.assertEqual(np.array_equal(dense, dense.T), not opposite)
            if not opposite:
                self.assertTrue(np.all(np.diag(dense) == 5))
            with self.assertRaises(ValueError):
                s @ [1]
            with self.assertRaises(TypeError):
                s @ np.ones(64, dtype=float)


if __name__ == "__main__":
    unittest.main()
