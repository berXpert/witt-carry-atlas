"""Blind finite stress tests. Fixed matrices are built before discovery."""
from collections import Counter
from functools import reduce

import numpy as np

from examples.chapter import partner
from wittdiscover import discover


def controls(seed):
    rng = np.random.default_rng(seed)
    digits = np.arange(81)[:,None] // (3**np.arange(4)) % 3
    order = rng.permutation(4)
    scores = rng.permutation(np.arange(-2,3))
    a = np.full((81,81),scores[-1])
    for k in reversed(range(4)):
        x = digits[:,order[k]]
        a[x[:,None] != x] = scores[k]
    yield "digital", a
    blocks = rng.integers(-4,5,(6,2,2))
    blocks[:,0,0] = 1
    yield "tensor", reduce(np.kron, blocks)
    # Different random populations, usually missing a large fraction of leaves.
    r, c = rng.integers(81,size=(2,64))
    yield "two-sided", sum((r[:,None]//3**k == c//3**k) for k in range(5))
    x = rng.integers(-30,31,(67,3))
    y = rng.integers(-30,31,(3,67))
    yield "rank 3", x @ y
    yield "unstructured", rng.integers(-4,5,(64,64))


def main():
    results = {}
    misses = Counter()
    for seed in range(32):
        for name, a in controls(seed):
            r = discover(a, seed=seed)
            if r.model is not None:
                assert r.status == "exact" and r.queries == a.size
                v = np.arange(len(a), dtype=int)
                np.testing.assert_array_equal(r.model @ v, a @ v)
            results.setdefault(name, Counter())[r.model.kind if r.model else r.status] += 1

        # Use a separate stream for the source defects. Count every incorrect
        # acceptance regardless of family or which probes encountered a defect.
        for errors in (1, 66):
            a = partner()
            pos = np.random.default_rng(1000+seed).choice(a.size, errors, replace=False)
            a.flat[pos] = 1 - a.flat[pos]
            report = discover(a, verify="sample", seed=seed)
            if report.model is not None:
                actual = np.array([[report.model[i,j] for j in range(81)] for i in range(81)])
                if not np.array_equal(actual, a):
                    misses[errors] += 1
            exact = discover(a, verify="full", seed=seed)
            if exact.model is not None:
                assert all(exact.model[i,j] == a[i,j] for i,j in np.ndindex(a.shape))
    for name, counts in results.items():
        print(name, dict(counts))
    for errors in (1, 66):
        print(errors, "flips, incorrect sampled acceptances", misses[errors], "/ 32")


if __name__ == "__main__":
    main()
