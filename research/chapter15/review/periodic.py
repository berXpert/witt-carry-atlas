"""Alternative finite certificate using the period of the linear recurrence."""
from functools import cache
from itertools import combinations, product
from math import comb

K = 26  # The first possible effect of changing the fourth digit.
Q = 3**(K+1)
L = 2*(13+K-3+K)
ZERO = (0,)*K
ONE = (1,)+ZERO[1:]


def mul(a, b, length, modulus):
    out = [0]*length
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[:length-i]):
                out[i+j] += x*y
    return tuple(x % modulus for x in out)


@cache
def cube(f):
    return mul(mul(f, f, L, Q), f, L, Q)


def start(w):
    # Ordinary reversal in t through degree L-1, then substitute t=1+s.
    powers = [(1, 1)]
    jets = {}
    constant = 1
    for j, a in enumerate(w + (0,)*(K-3), 1):
        q = 3**j
        constant += q*a
        v = [1]+[0]*(L-1)
        if q < L:
            v[q] += constant
        for i, f in enumerate(powers):
            powers[i] = cube(f)
            for d, x in enumerate(powers[i]):
                v[d] -= 3**i*x
        assert v[0] % Q == 0 and all(x % q == 0 for x in v)
        f = tuple((x % Q)//q for x in v)
        powers.append(f)
        g = [sum(f[r]*comb(q-r, d-r) for r in range(1, d+1)) % 3
             for d in range(1, min(q+1, L))]
        assert not any(g[1::2]) and g[0] == 2
        jets[j] = tuple(g[::2])
    return jets


@cache
def multiplier(g, age):
    # Include minus sign and the lag shift in each convolution kernel.
    b = (3**age-1)//2-age
    f = (0,)*b + (2,) + (0,)*(K-b-1)
    for _ in range(3**age-1):
        f = mul(f, g, K, 3)
    return f


def advance(state, kernels):
    rows = [mul(x, y, K, 3) for x, y in zip(state, kernels)]
    return (tuple(sum(col) % 3 for col in zip(*rows)),) + state[:2]


def normalize(f):
    assert f[0]
    return f if f[0] == 1 else tuple(-x % 3 for x in f)


def check():
    words = {w: start(w) for w in product((0, 1, -1), repeat=3)}
    stable = words[(0, 0, 0)][K][:K]
    fixed = [multiplier(stable, r) for r in range(1, 4)]
    candidates, seeds = set(), set()
    for w, v in combinations(words, 2):
        i = next(i+1 for i, (x, y) in enumerate(zip(w, v)) if x != y)
        state = ()
        for n in range(5, K+1):
            b = (3**i-1)//2+n-i
            e = tuple((x-y) % 3 for x, y in zip(words[w][n], words[v][n]))
            assert len(e) >= b+K and not any(e[:b])
            state = (e[b:b+K],) + state[:2]
            candidates.add(normalize(state[0]))
        seeds.add(state)
    for jets in words.values():
        for j in range(1, K+1):
            assert jets[j][:j] == stable[:j]
        for i in range(4, K+1):
            state = ONE, ZERO, ZERO
            for n in range(i+1, K+1):
                state = advance(state, [multiplier(jets[n-r][:K], r) for r in (1, 2, 3)])
                candidates.add(normalize(state[0]))
            seeds.add(state)
    for state in seeds:
        for offset in range(1, 2*K+28):
            state = advance(state, fixed)
            candidates.add(normalize(state[0]))
            if offset == 2*K:
                middle = state
        assert all((x+y) % 3 == 0 for f, g in zip(middle, state) for x, y in zip(f, g))
    assert (len(seeds), len(candidates)) == (754, 32960)
    print(len(seeds), "seeds,", len(candidates), "normalized jets")
    # Multiplication by (1-u)^j, 0 <= j < 27, includes every inverse.
    bound = K
    for e in candidates:
        for _ in range(27):
            bound = min(bound, max(i for i, x in enumerate(e) if x))
            e = (1,) + tuple((x-y) % 3 for x, y in zip(e[1:], e))
    print("lower bound on residual degree in t:", 2*bound)
    assert bound == 14


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check()
