"""Check the middle word counts in K_L^2, including the 3-adic lift."""
from collections import Counter, defaultdict

from atlas import Plan
import numpy as np


def period(m):
    """Sufficient uniform period for a pair of slopes, not necessarily least."""
    q = 1
    while q <= 2*m*m:
        q *= 3
    return q


def square_action(plan, length, suffix_sums, h=1):
    """Return K_length^2 v modulo 3^h as a function of the row key.

    suffix_sums[y] is the sum of v on columns with suffix key y.
    For remainders above 10 use another method instead of listing 4^r keys.
    """
    if h < 1 or length < 0 or len(suffix_sums) != plan.size:
        raise ValueError("bad precision, length or input")
    r = length % (period(plan.m) * 3**(h-1))
    if r > 10:
        raise ValueError("residual length exceeds the enumeration cutoff")
    mod = 3**h
    bins = np.zeros(plan.size, dtype=object)
    p, q = plan.keys(r), plan.keys(r, suffix=True)
    v = np.array([int(x) % mod for x in suffix_sums], dtype=object)
    np.add.at(bins, q, v[p])
    return bins % mod


def single_period(plan, preimages):
    # First annihilating power of T-I on the zero impulse.
    x = np.zeros(plan.size, dtype=np.int16)
    x[0] = 1
    for k in range(1, plan.m*(plan.m+1) + 2):
        x = (x[preimages].sum(axis=0, dtype=np.int16) - x) % 3
        if not x.any():
            q = 1
            while q < k:
                q *= 3
            return k, q
    raise AssertionError("weight bound")


def residual_rank(p, q):
    """Sparse F3 elimination of the middle table, rows Q and columns P."""
    rows = defaultdict(dict)
    for (x, y), c in Counter(zip(q.tolist(), p.tolist())).items():
        if c % 3:
            rows[x][y] = c % 3
    pivots = {}
    for row in sorted(rows.values(), key=len):
        while row:
            i = min(row)
            d = row[i]
            if i not in pivots:
                pivots[i] = {k: a*d % 3 for k, a in row.items()}
                break
            for k, a in pivots[i].items():
                value = (row.get(k, 0) - a*d) % 3
                if value:
                    row[k] = value
                else:
                    row.pop(k, None)
    return len(pivots)


def full(plan):
    """All starts (x,0). Endpoints (0,y) give the full middle table."""
    n = plan.size
    src = [(g[:, None]*n + g[None, :]).ravel() for g in plan.backward]
    start = np.zeros((n, n*n), dtype=np.int16)
    start[np.arange(n), np.arange(n)*n] = 1
    v = start.copy()
    q = period(plan.m)
    for k in range(1, 3*q + 1):
        v = sum(v[:, s] for s in src) % 9
        if k <= 4:
            p, r = plan.keys(k), plan.keys(k, suffix=True)
            middle = np.bincount(r*n + p, minlength=n*n).reshape(n, n)
            assert np.array_equal(v[:, :n], middle % 9)
            mat = (p[:, None] == r).astype(np.int64)
            assert np.array_equal(mat @ mat, middle[p[:, None], r])
            assert np.trace(mat @ mat @ mat) == int((p == 0).sum())**3
            if plan.m == 2 and k == 3:
                assert np.count_nonzero(middle % 3) == 17
        if k == q:
            assert np.array_equal(v % 3, start)
        if k == q + 2:
            p, r = plan.keys(2), plan.keys(2, suffix=True)
            direct = np.bincount(r*n + p, minlength=n*n).reshape(n, n)
            assert np.array_equal(v[:, :n] % 3, direct % 3)
    assert np.array_equal(v, start)
    for h in [1, 2]:
        vector = np.arange(1, n + 1)
        got = square_action(plan, q * 3**(h-1), vector, h)
        assert got[0] == 1 and not got[1:].any()
    print("all middle keys m", plan.m, "periods mod 3 and 9", q, 3*q)


def paired_slice(plan):
    """Direct paired evolution on a closed orbit for m=9.

    Retain ordered pairs (x,y) sharing six leading trits and with seventh
    trits differing by one. Enumerate x and the last two trits of y.
    """
    n = plan.size
    assert n == 3**9
    x = np.repeat(np.arange(n, dtype=np.int32), 9)
    y = (x // 27)*27 + (x // 9 + 1) % 3 * 9 + np.arange(len(x)) % 9
    src = []
    for g in plan.backward:
        i = g[x]*9 + g[y] % 9
        assert np.array_equal(x[i], g[x]) and np.array_equal(y[i], g[y])
        src.append(i)
    # Initial pair (18,0) differs in trit seven. Counts are reduced each step.
    v = np.zeros(len(x), dtype=np.int16)
    v[18*9] = 1
    start = v.copy()
    q = period(plan.m)
    for k in range(1, 3*q+1):
        v = sum(v[s] for s in src) % 9
        if k == q:
            assert np.array_equal(v % 3, start)
    assert np.array_equal(v, start)
    print("paired slice", len(x), "states, steps", q, 3*q, "OK")


def main():
    for m in range(1, 5):
        full(Plan(m))
    for m in range(1, 12):
        plan = Plan(m)
        plus = single_period(plan, plan.backward)
        minus = single_period(plan, plan.forward)
        assert plus == minus
        print("zero impulse m", m, "annihilator, period", *plus)
        if m == 9:
            assert plus == (69, 81)
            paired_slice(plan)
            p = plan.factor_bins([[1]*4]*period(m))
            q = plan.factor_bins([[1]*4]*period(m), suffix=True)
            assert p.min() > 0 and q.min() > 0
            assert p[0] == q[0] and p[0] % 3 == 1
            assert not (p[1:] % 3).any() and not (q[1:] % 3).any()
            for r, target in enumerate([1, 3, 9, 33, 129, 507, 1929, 6492]):
                x, y = plan.keys(r), plan.keys(r, suffix=True)
                rank = residual_rank(x, y)
                assert rank == target
                print("length", period(m)+r, "rank K^2", rank)
            local = [[1+(i+j) % 4 for j in range(4)] for i in range(period(m))]
            mass = plan.factor_bins(local, suffix=True)
            output = square_action(plan, period(m), mass)
            assert output[0] == 1 and not output[1:].any()
            print("zeros at L=243", p[0])
            print("ones at L=243", p @ q)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("leave assertions enabled")
    main()
