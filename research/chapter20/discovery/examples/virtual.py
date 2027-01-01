"""Learn two huge examples using scalar entries only. Compare to hidden generators."""
from math import prod
from random import Random

import numpy as np

from wittdiscover import discover


def tensor(side, m=128):
    """Two independent dense integer functions, with bit zero least significant."""
    if side == 0:
        blocks = [((1,2+k%3),(3+k%5,-1-k%7)) for k in range(m)]
    else:
        blocks = [((1,-2-k%5),(2+k%7,4+k%3)) for k in range(m)]

    def entry(i, j):
        return prod(b[i>>k & 1][j>>k & 1] for k,b in enumerate(blocks))

    return entry, list(reversed(blocks))


def scrambled(m=100):
    """Digit position and score order are separate, unrelated permutations."""
    order = Random(35).sample(range(m), m)
    scores = Random(58).sample(range(-500,500), m+1)

    def entry(i, j):
        for k,p in enumerate(order):
            if i//3**p % 3 != j//3**p % 3:
                return scores[k]
        return scores[-1]

    return entry, order, scores


def learn(entry, n):
    calls = set()

    def oracle(i,j):
        assert (i,j) not in calls
        calls.add((i,j))
        return entry(i,j)

    report = discover(oracle, n, seed=35, budget=4096)
    assert report.status == "sampled" and len(calls) == report.queries
    return report


def run():
    n = 2**128
    f, left = tensor(0)
    g, right = tensor(1)
    a, b = learn(f,n), learn(g,n)
    assert a.model.rule.factors == tuple(left) and b.model.rule.factors == tuple(right)
    p = a.model @ b.model
    # Independent verification by recovering every local factor of the product.
    blocks = np.asarray(left,dtype=object) @ np.asarray(right,dtype=object)
    np.testing.assert_array_equal(p.rule.factors, blocks)
    assert p.status == "sampled" and p.slots == 512
    assert p[0,0] == prod(block[0][0] for block in blocks)
    out = p.apply_factors([(1,-1)]*128)
    np.testing.assert_array_equal(out, blocks @ np.array([1,-1], dtype=object))
    for label, r in (("tensor A",a), ("tensor B",b)):
        print(label, r.fit_queries, "fit +", r.checked, "test,", r.model.slots, "stored")
    print("tensor product entry (32,58)", p[32,58])

    entry, order, scores = scrambled()
    h = learn(entry, 3**100)
    assert h.model.rule.order == tuple(order)
    assert h.model.rule.scores == tuple(scores)
    square = h.model @ h.model
    assert square[0,0] == scores[-1]**2 + sum(
        2*3**(99-k)*x*x for k,x in enumerate(scores[:-1]))
    assert square.slots == 202
    print("digit order", h.fit_queries, "fit +", h.checked, "test,", h.model.slots, "stored")
    print("first eight priorities", order[:8], "square diagonal", square[0,0])
    return a, b, h


if __name__ == "__main__":
    run()
