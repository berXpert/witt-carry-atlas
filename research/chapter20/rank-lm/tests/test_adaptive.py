"""Independent exhaustive controls for the budgeted group selector."""
from itertools import product
from random import Random
import unittest

from wittrank.adaptive import choose


def exhaustive(rows, width, reference, exact):
    target = len(rows) * 4 * width**2 // reference
    feasible = []
    for path in product(*rows):
        spend = sum(4 * width**2 // g for g in path)
        if spend > target or (exact and spend != target):
            continue
        penalty = sum(row[g] for row, g in zip(rows, path))
        feasible.append((penalty, sum(g != reference for g in path), path))
    return min(feasible)[2] if feasible else None


class AllocationTests(unittest.TestCase):
    def test_reallocation(self):
        # Two narrower modules pay for one wider module.
        scores = [{1: -15, 2: 0, 4: 7, 8: 12}, {4: 0, 8: 1},
                  {4: 0, 8: 1}, {4: 0, 8: 3}, {4: 0, 8: 3}]
        groups = choose(scores, 64)
        self.assertEqual(groups, (2, 8, 8, 4, 4))
        self.assertEqual(sum(4 * 64**2 // g for g in groups), 5 * 64**2)

    def test_brute_force(self):
        rng = Random(35)
        for width, reference, candidates in [(64, 4, (1, 2, 4, 8)),
                                              (36, 3, (1, 2, 3, 6, 9))]:
            for count in range(1, 7):
                for _ in range(10):
                    rows = []
                    for i in range(count):
                        options = rng.sample(candidates, rng.randint(1, len(candidates)))
                        rows.append({g: rng.randint(-3, 5) / 8 for g in options})
                    for exact in (True, False):
                        expected = exhaustive(rows, width, reference, exact)
                        if expected is None:
                            with self.assertRaises(ValueError):
                                choose(rows, width, reference, exact)
                        else:
                            self.assertEqual(choose(rows, width, reference, exact), expected)

    def test_ties_and_determinism(self):
        rows = [{2: 1., 8: 1., 4: 1.}] * 5
        for exact in (True, False):
            self.assertEqual(choose(rows, 32, exact=exact), (4,) * 5)
        tied = [{8: 0., 2: 0.}] * 3
        self.assertEqual(choose(tied, 32), (2, 8, 8))
        self.assertEqual(choose([{2: 0., 8: 0.}] * 3, 32), (2, 8, 8))
        # Equal large terms must not erase a small difference in the middle.
        rows = [{4: 1e20}, {4: 1., 8: 0.}, {4: -1e20}]
        self.assertEqual(choose(rows, 32, exact=False), (4, 8, 4))

    def test_infeasible_and_maximum(self):
        with self.assertRaises(ValueError):
            choose([{8: 0}], 32)
        self.assertEqual(choose([{8: 0}], 32, exact=False), (8,))
        with self.assertRaises(ValueError):
            choose([{1: 0}], 32, exact=False)
        rows = [{4: 0, 8: -1}] * 3
        self.assertEqual(choose(rows, 32), (4, 4, 4))
        self.assertEqual(choose(rows, 32, exact=False), (8, 8, 8))

    def test_validation(self):
        for scores in ([], [{}], [None], [{0: 1}], [{True: 1}], [{3: 1}],
                       [{2.0: 0}], [{-1: 1}]):
            with self.assertRaises(ValueError):
                choose(scores, 32)
        for bad in ("1.0", None, 1j, True, float("inf"), float("nan")):
            with self.assertRaises(ValueError):
                choose([{4: bad}], 32)
        for width, reference in ((0, 1), (8.0, 2), (8, 3), (8, 0), (8, -1)):
            with self.assertRaises(ValueError):
                choose([{4: 0}], width, reference)
        with self.assertRaises(ValueError):
            choose([{4: 1}], 8, exact="False")
