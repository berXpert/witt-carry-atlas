"""Chapter 15 contact review. Run from any directory with Python 3.10+."""
from functools import cache
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "chapter15" / "review"))
from check import response, translate  # ordinary t-coordinate implementation


K = 36  # first omitted age has displacement (3**4-1)//2 - 4 = 36
M = 2*K + 10  # number of centered coefficients, up to b_K(3) + K - 1
PERIOD = 81
TRITS = (0, 1, -1)


def m(j):
    return (3**j - 1)//2


@cache
def cube(row):
    # Base 2**40 prevents carries even before reduction modulo 3**5.
    assert len(row) == M and M**2 * 242**3 < 2**40
    value = int.from_bytes(b"".join(x.to_bytes(5, "little") for x in row), "little")
    data = (value**3).to_bytes(15*M, "little")
    return tuple(int.from_bytes(data[j:j+5], "little") % 243 for j in range(0, 5*M, 5))


@cache
def direct(j):
    return tuple(2*comb(3**j, 2*i+1) for i in range(M))


def centered(prefix):
    """Compute reversed rows directly in z=(t-1)^2. Use balanced lifts."""
    rows = {}
    c = 1
    for j in range(1, K+1):
        q = 3**j
        row = list(direct(j))
        if m(j) < M:
            c += q*prefix[j-1]
            row[m(j)] += c - 3**q
        for r in range(1, min(5, j)):
            power = rows[j-r]
            for _ in range(r):
                power = cube(power)
            for d in range(m(r), M):
                row[d] -= 3**(j-r)*power[d-m(r)]
        assert all(x % q == 0 for x in row)
        rows[j] = tuple((x//q) % 3 for x in row)
    return rows


def census(jets, n):
    """Scan all degree slots and measure contact at zero and one."""
    def order(x):
        return ((x & -x).bit_length() - 1)//8

    words = {}
    for w in product("012", repeat=n-1):
        f = response("".join(w))
        g = translate(f, 1)
        assert not any(g[1::2])  # reflection
        prefix = tuple(TRITS[int(x)] for x in w[:4])
        assert tuple(g[::-2][:M]) == jets[prefix][n]
        words["".join(w)] = int.from_bytes(bytes(f), "little"), int.from_bytes(bytes(g), "little")
    counts, best = [0]*n, [None]*n
    for w, v in combinations(words, 2):
        i = next(j for j in range(1, n) if w[j-1] != v[j-1])
        a, b = words[w]
        c, d = words[v]
        degree = ((a ^ c).bit_length() - 1)//8
        assert degree == 3**n - 3**i - 2*(n-i)
        r, s = order(a ^ c), order(b ^ d)
        observation = (degree - 2*r - s, w, v, r, s)
        counts[i] += 1
        if best[i] is None or observation < best[i]:
            best[i] = observation
    assert sum(counts) == comb(3**(n-1), 2)
    if n == 6:
        assert [x[0] for x in best[1:]] == [640, 624, 598, 548, 372]
    else:
        assert [x[0] for x in best[1:]] == [2024, 2020, 1986, 1926, 1752, 1288]
    for i in range(1, n):
        print(n, i, counts[i], *best[i])


# Linear recurrence arithmetic. Three convolutions sum to at most 12*K
# in each lane. Always reduce coefficients before a subsequent product.
assert 12*K < 2**16


def pack(row):
    return sum(x << (16*i) for i, x in enumerate(row))


def reduce_row(f):
    return pack(((f >> (16*i)) & 65535) % 3 for i in range(K))


@cache
def kernel(g, r):
    x = 2 << (16*(m(r)-r))
    y = pack(g[:K])
    for _ in range(3**r - 1):
        x = reduce_row(x*y)
    return x


def advance(state, kernels):
    x = reduce_row(sum(f*g for f, g in zip(state, kernels)))
    return (x,) + state[:2]


def certificate(jets):
    seeds, candidates = set(), set()

    def record(state):
        x = state[0]
        assert (x & 65535) in (1, 2)
        candidates.add(x if (x & 65535) == 1 else reduce_row(2*x))

    for w, v in combinations(jets, 2):
        i = next(j+1 for j in range(4) if w[j] != v[j])
        if i == 4:
            continue  # handled by the linear start below
        state = ()
        for j in range(5, K+1):
            b = m(i) + j - i
            a, c = jets[w][j], jets[v][j]
            assert b+K <= M and a[:b] == c[:b]
            state = (pack((a[d]-c[d]) % 3 for d in range(b, b+K)),) + state[:2]
            record(state)
        seeds.add(state)

    fixed = jets[(0,)*4][K][:K]
    for w, rows in jets.items():
        assert all(rows[j][:j] == fixed[:j] for j in rows)
        if w[3]:
            continue  # kernels use only the first three slots
        for i in range(4, K+1):
            state = (1, 0, 0)
            for j in range(i+1, K+1):
                state = advance(state, [kernel(rows[j-r][:K], r) for r in (1, 2, 3)])
                record(state)
            seeds.add(state)

    kernels = [kernel(fixed, r) for r in (1, 2, 3)]
    for state in seeds:
        for j in range(1, 2*K + PERIOD + 1):
            state = advance(state, kernels)
            record(state)
            if j == 2*K:
                middle = state
        assert all(reduce_row(x+y) == 0 for x, y in zip(middle, state))

    print("seeds, normalized readings", len(seeds), len(candidates))
    assert (len(seeds), len(candidates)) == (1240, 130540)
    factors = [pack((-1)**i * comb(a, i) % 3 for i in range(K)) for a in range(PERIOD)]
    bound = K
    for x in candidates:
        for y in factors:
            z = x*y
            d = K-1
            while ((z >> (16*d)) & 65535) % 3 == 0:
                d -= 1
            bound = min(bound, d)
    print("lower bound on residual degree in t", 2*bound)
    assert bound == 20


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    jets = {w: centered(w) for w in product(TRITS, repeat=4)}
    for n in (6, 7):
        census(jets, n)
    certificate(jets)
