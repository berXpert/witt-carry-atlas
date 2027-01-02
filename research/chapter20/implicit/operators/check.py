"""Independent polynomial controls and full explicit-input operator checks."""
from itertools import product
from time import perf_counter
from statistics import median

import numpy as np

from atlas import Plan, group, profile, CrossProduct, solve_shifted


def word(index, length):
    return "".join("ABCD"[index // 4**k % 4] for k in reversed(range(length)))


def direct(order, length):
    """Full column polynomials, two raw sign pairs per block, no slope code."""
    p = np.ones((1, 1), dtype=np.int64)
    q = np.zeros_like(p)
    for _ in range(length):
        # ABCD are 2111, 2112, 2211, 2212. At each pair the first sign is fixed.
        for a, b in [(2, 2), (1, 1)]:
            c = np.tile([[1], [2]], (len(p), 1))
            p = p.repeat(2, axis=0)
            q = q.repeat(2, axis=0)
            inc = ((a - c*b*b)*p + c*b*q) % 3
            p = (np.pad(p, ((0, 0), (0, 1))) + np.pad(inc, ((0, 0), (1, 0)))) % 3
            q = (np.pad(q, ((0, 0), (0, 1))) + np.pad(b*inc, ((0, 0), (1, 0)))) % 3
    return np.logical_and.accumulate(q[:, :order+1] == 0, axis=1)


def small():
    m = 5
    plan = Plan(m)
    p, q = plan.keys(3), plan.keys(4, suffix=True)
    assert all(plan.key(word(i, 3)) == k for i, k in enumerate(p))
    assert all(plan.key(word(i, 4), suffix=True) == k for i, k in enumerate(q))
    exact = direct(m, 7).reshape(len(p), len(q), m+1)
    for k in range(m+1):
        div = 3**(m-k)
        assert np.array_equal(exact[:, :, k], p[:, None] // div == q // div)
    a = [2, -1, 5, 0, 3, -7]
    b = [1, 4, 1, 2, 5, 2]
    left, right = exact @ np.array(a), exact @ np.array(b)
    rng = np.random.default_rng(35)
    v = rng.integers(-50, 51, len(q))
    bins = group(q, v, plan.size)
    assert np.array_equal(left @ v, profile(bins, a)[p])
    assert np.array_equal(left.T @ v[:64], profile(group(p, v[:64], plan.size), a)[q])
    cross = CrossProduct(bins, a, b)
    truth = (left * v) @ right.T
    assert np.array_equal([[cross.entry(x, y) for y in p] for x in p], truth)
    # Independent factorized input checks for both orientations with negative factors.
    for ids, side, n in [(p, False, 3), (q, True, 4)]:
        factors = rng.integers(-3, 4, (n, 4))
        values = [np.prod(factors[np.arange(n), w]) for w in product(range(4), repeat=n)]
        assert np.array_equal(plan.factor_bins(factors, side), group(ids, values, plan.size))
    assert group(np.zeros(4, dtype=int), np.full(4, 2**62, dtype=np.int64), 1)[0] == 2**64
    same = sum(c * ((p[:, None] // 3**(m-k)) == (p // 3**(m-k))) for k, c in enumerate(b))
    rhs = v[:64]
    potential = solve_shifted(np.bincount(p, minlength=plan.size),
                              group(p, rhs, plan.size), b, 2)
    ref = np.linalg.solve(same + 2 * np.eye(len(p)), rhs)
    assert np.max(np.abs(ref - (rhs - potential[p]) / 2)) < 1e-10
    print("small: 16,384 direct polynomials, 6 thresholds, signed products, solve OK")


def reaches_all(src, dst, n):
    seen = np.zeros(n, dtype=bool)
    seen[0] = True
    for radius in range(n):
        size = seen.sum()
        if size == n:
            return radius
        seen[dst[seen[src]]] = True
        if size == seen.sum():
            break
    raise AssertionError("not connected")


def sectors(p, q, m):
    """Edges q→p, each labeled by one word. Check both reachability directions."""
    assert np.array_equal(p == 0, q == 0)
    populations = []
    for j in range(1, m+1):
        width = 3**(m-j)
        keep = (p >= width) & (p < 3*width)
        x, y = p[keep] - width, q[keep] - width
        assert np.all((x // width + y // width) == 1)
        reaches_all(x, y, 2*width)
        reaches_all(y, x, 2*width)
        populations.append(len(x))
    print("strongly connected sectors", populations, "plus zero", int((p == 0).sum()))


def median_ms(fn):
    times = []
    for _ in range(9):
        start = perf_counter()
        value = fn()
        times.append((perf_counter() - start)*1000)
    return round(median(times[2:]), 3), value


def explicit():
    setup, plan = median_ms(lambda: Plan(9))
    prep, (p, q) = median_ms(lambda: (plan.keys(10), plan.keys(10, suffix=True)))
    assert len(p) == len(q) == 2**20
    rng = np.random.default_rng(35)
    v = rng.integers(-1000, 1001, len(q))
    a = np.bincount(p, minlength=plan.size)
    b = np.bincount(q, minlength=plan.size)
    assert a.min() > 0 and b.min() > 0
    assert a @ b == 55975188 and a[0] == b[0] == 24
    assert np.bincount(plan.keys(9), minlength=plan.size) @ b == 14007708
    # Every weight is supplied individually and every result is written.
    apply_ms, out = median_ms(lambda: group(q, v, plan.size)[p])
    graded_ms, graded = median_ms(lambda: profile(group(q, v, plan.size), [1]*10)[p])
    # Independent aggregate by sorting the keys, with one reduction per segment.
    order = q.argsort()
    offsets = np.r_[0, np.cumsum(b)[:-1]]
    assert np.array_equal(out, np.add.reduceat(v[order], offsets)[p])
    # Sample direct comparisons on full rows, including every graded level.
    for i in [0, 35, 58, 7000, 134221, len(p)-1]:
        assert out[i] == v[p[i] == q].sum()
        ref = sum(v[p[i] // 3**j == q // 3**j].sum() for j in range(10))
        assert graded[i] == ref
    assert out.sum() == v @ a[q]
    # Exact adjoint power over F3. A = K K^T, A^4 = A^2.
    live = (a*b) % 3 != 0
    assert live.sum() == 8964
    z = v % 3
    for step in range(1, 5):
        z = group(q, group(p, z, plan.size)[q] % 3, plan.size)[p] % 3
        if step == 2:
            squared = z.copy()
    shortcut = (group(p, v, plan.size) % 3 * (b % 3)**2 * (a % 3) % 3)[p]
    assert np.array_equal(z, squared) and np.array_equal(z, shortcut)
    print("explicit: shape", (len(p), len(q)), "ones", a @ b, "rank", plan.size)
    print("rank of (K K^T)^2 over F3", live.sum(), "checksums", out.sum(), graded.sum())
    print("median ms: compile", setup, "keys", prep, "K v", apply_ms, "graded", graded_ms)
    print("key arrays + permutations, bytes", p.nbytes + q.nbytes + 2*plan.forward.nbytes)
    sectors(p, q, plan.m)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("leave assertions enabled")
    small()
    explicit()
