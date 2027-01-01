"""2^128 by 2^128 operators. Neither words nor full vectors are enumerated."""
from time import perf_counter

import numpy as np

from atlas import Plan, ancestors, profile, CrossProduct, solve_shifted

LENGTH = 64
N = 4**LENGTH
DEPTH = 9
ROW = "C"*29 + "B"*35
OTHER = "ABCD"*16


def test_solve(plan, counts):
    # b=2 for even D parity and 0 otherwise, indexed by prefix words.
    signs = plan.factor_bins([[1, 1, 1, -1]] * LENGTH)
    rhs = counts + signs
    assert int(rhs.sum()) == N + 2**LENGTH
    assert ((rhs % 2 == 0) & (rhs > 0) & (rhs < 2*counts)).all()
    multiplicities = [counts - rhs//2, rhs//2]
    weights = [3**k for k in range(DEPTH+1)]
    # (I + H/N) x = b, where H compares two prefix keys on the same side.
    potential = solve_shifted(counts, rhs, [w/N for w in weights], 1)
    answers = [-potential, 2-potential]
    # Exact residual for the rounded results, at BOTH parities in EVERY bin.
    ratios = [[float(x).as_integer_ratio() for x in values] for values in answers]
    den = max(q for vv in ratios for _, q in vv)
    scaled = [np.array([a*(den//q) for a, q in vv], dtype=object) for vv in ratios]
    sums = sum(c*y for c, y in zip(multiplicities, scaled))
    interaction = profile(sums, weights)
    err_num = max(max(abs(N*(x - b*den) + interaction)) for x, b in zip(scaled, [0, 2]))
    assert err_num * 10**12 < den * N
    print("solve |residual| max", err_num, "/", den*N, "=", err_num/(den*N))
    print("solution at 35", answers[0 if ROW.count("D") % 2 else 1][plan.key(ROW)])


def demo():
    started = perf_counter()
    plan = Plan(DEPTH)
    a = [1] * (DEPTH + 1)
    b = [3**k for k in range(DEPTH + 1)]
    # W(w) is a product of positive weights rotating with letter position.
    local = [[1 + (k + i) % 4 for i in range(4)] for k in range(LENGTH)]
    uniform = [[1]*4] * LENGTH
    p = plan.factor_bins(uniform)
    q = plan.factor_bins(uniform, suffix=True)
    mass = plan.factor_bins(local, suffix=True)
    assert p.sum() == q.sum() == N and mass.sum() == 10**LENGTH
    assert min(p) > 0 and min(q) > 0 and min(mass) > 0
    matches = [int(x @ y) for x, y in zip(ancestors(p), ancestors(q))]
    assert matches[0] == N*N
    # Unsplit control, and a separate forward pass with positional weights.
    assert matches[-1] == plan.factor_bins(uniform*2)[0]
    assert p @ mass == plan.factor_bins(uniform + local)[0]
    weighted = profile(mass, a)
    assert p @ weighted == sum(x @ y for x, y in zip(ancestors(p), ancestors(mass)))
    assert plan.factor_bins(local + uniform)[0] == plan.factor_bins(local) @ q
    print("order", N, "entries", N*N)
    print("ones at cutoff", matches[-1])
    print("uniform probability", matches[-1]/(N*N))
    print("weighted output at 35", weighted[plan.key(ROW)])
    print("weighted checksum", p @ weighted)

    # A dense weighted matrix product, and separate sums over all middle keys.
    cross = CrossProduct(mass, a, b)
    def scores(k, coeff):
        ids = np.arange(plan.size)
        return sum(c * (ids // 3**i == k // 3**i)
                   for i, c in enumerate(reversed(coeff)))

    rows = [plan.key(s) for s in [ROW, OTHER, "C"*64, "B"*34+"C"*30, "C"*26+"B"*38]]
    for x in rows:
        assert scores(x, a) @ mass == weighted[x]
        for y in rows:
            assert (scores(x, a)*scores(y, b)) @ mass == cross.entry(x, y)
    print("weighted cross-product at 35 vs ABCD repeated", cross.entry(rows[0], rows[1]))
    print("cross-product tree cells", sum(len(v) for v in cross.levels))
    print("odd trace base", p[0])
    print("F3: rank K, Gram, Gram squared", plan.size,
          np.count_nonzero(q % 3), np.count_nonzero((p*q) % 3))
    test_solve(plan, p)
    print("demo with controls (s)", round(perf_counter()-started, 3))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("leave assertions enabled")
    demo()
