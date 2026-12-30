"""Two odd prefix pivots by the weighted ghost recurrence. Python 3.9+."""
from collections import defaultdict
from functools import lru_cache
from math import comb


def pivot(r, n):
    """X_r times the squares through n-1, with all earlier exponents zero."""
    budget = 2*(3**r - 1)
    assert r in (1, 2) and budget <= 16
    # Digit b>r occupies the base-four place 4**(b-1); its cube vanishes.
    mask = sum(4**b for b in range(r, n))

    def multiply(f, g, limit):
        out = defaultdict(int)
        groups = [[] for _ in range(limit+1)]
        for (e, v), y in g.items():
            for h in range(e, limit+1):
                groups[h].append((e, v, y))
        for (d, u), x in f.items():
            if d > limit:
                continue
            for e, v, y in groups[limit-d]:
                w = u+v
                # Two twos give four. With this excluded, detect a three.
                if (u & v & (2*mask)) or (w & (w >> 1) & mask):
                    continue
                out[d+e, w] += x*y
        return {k: v % 27 for k, v in out.items() if v % 27}

    def power(f, a, limit):
        if a == 1:
            return {k: v for k, v in f.items() if k[0] <= limit}
        t = power(f, a//2, limit)
        u = multiply(t, t, limit)
        return multiply(u, f, limit) if a % 2 else u

    state = {}
    transitions = defaultdict(list)
    for m in range(1, n+2):
        numerator = defaultdict(int)
        for j in range(1, min(3**m, budget+2)):
            numerator[j-1, 0] = -9*comb(3**m, j)//3**m
        for k in range(1, min(m, 3)):
            l, q = m-k, 3**k
            c = state[l].copy()
            if r < l:
                c[0, 4**(l-1)] = 1
            if q-1 <= budget:
                for (e, w), x in power(c, q, budget+1-q).items():
                    numerator[e+q-1, w] -= (9//q)*x
            shift = q-1-2*k
            if l >= r and shift <= budget:
                for (e, w), x in power(c, q-1, budget-shift).items():
                    if x % 3:
                        transitions[m, e+shift].append((w, -x % 3, l))
        assert all(v % 9 == 0 for v in numerator.values())
        state[m] = {k: v//9 % 3 for k, v in numerator.items() if v % 27}

    @lru_cache(None)
    def coefficient(m, e, w):
        if m == r:
            return int(e == 0 and w == 0)
        total = 0
        for d in range(e+1):
            for u, x, l in transitions[m, d]:
                # Lower state has no digits at or above l. A borrow between
                # base-four digits makes the XOR nonzero on a low bit.
                v = w-u
                if 0 <= v < 4**(l-1) and not ((w ^ u ^ v) & mask):
                    total += x*coefficient(l, e-d, v)
        return total % 3

    return [coefficient(i+1, budget, sum(2*4**(b-1) for b in range(r+1, i)))
            for i in range(3, n+1)]


if __name__ == '__main__':
    assert __debug__
    for r, n in [(1, 6), (2, 12)]:
        values = pivot(r, n)
        print('r', r, 'n 3 through', n, 'coefficients', *values, flush=True)
        assert values[-1] == r-1
