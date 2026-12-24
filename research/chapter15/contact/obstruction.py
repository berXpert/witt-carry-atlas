"""Finite part of the residual degree proof. See README.md for the reductions."""
from functools import lru_cache
from itertools import combinations, product
from math import comb

from contact import centered, words

K = 16
ZERO = (0,) * K
ONE = (1,) + ZERO[1:]


def m(j):
    return (3**j-1)//2


def cube(f):
    """Exact schoolbook cube, truncated to the given width."""
    length = len(f)
    square = [sum(f[j]*f[k-j] for j in range(k+1)) for k in range(length)]
    return tuple(sum(f[j]*square[k-j] for j in range(k+1)) for k in range(length))


@lru_cache(None)
def rows(v):
    """Reversed integral ghosts, zero-extended input, through u^41 or full."""
    length = m(3) + (K-3) + K
    out = {}
    constant = 1
    for j in range(1, K+1):
        q = 3**j
        if j <= len(v):
            constant += q * (0, 1, -1)[int(v[j-1])]
        h = [2*comb(q, 2*l+1) for l in range(min(length, m(j)+1))]
        if m(j) < length:
            h[-1] += constant - 3**q
        for r in range(1, j):
            if m(r) >= length:
                break
            f = out[j-r] + (0,)*(length-len(out[j-r]))
            for _ in range(r):
                f = cube(f)
            for k, x in enumerate(f[:len(h)-m(r)]):
                h[k+m(r)] -= 3**(j-r)*x
        assert all(x % q == 0 for x in h)
        out[j] = tuple(x//q for x in h)
    return {j: tuple(x % 3 for x in row) for j, row in out.items()}


def diff(w, v, i, j):
    b = m(i)+j-i
    f, h = rows(w)[j], rows(v)[j]
    assert len(f) == len(h) >= b+K and f[:b] == h[:b] and f[b] != h[b]
    return tuple((f[k]-h[k]) % 3 for k in range(b, b+K))


@lru_cache(None)
def mul(f, g):
    """Multiplication in F_3[u]/(u^16)."""
    assert len(f) == len(g) == K
    return tuple(sum(f[j]*g[k-j] for j in range(k+1)) % 3 for k in range(K))


@lru_cache(None)
def power(f, k):
    if not k:
        return ONE
    half = power(f, k//2)
    square = mul(half, half)
    return mul(square, f) if k % 2 else square


def step(j, v, state):
    """Three linear terms. For j=17 this is also the stationary step."""
    h = [0]*K
    for r, e in enumerate(state, 1):
        if e == ZERO:
            continue
        f = rows(v)[j-r][:K]
        term = mul(power(f, 3**r-1), e)
        d = m(r)-r
        for k in range(K-d):
            h[k+d] -= term[k]
    return (tuple(x % 3 for x in h),) + state[:-1]


def initial():
    early, starts = set(), set()
    stable = rows('000')[K][:K]
    print('Stable G', stable)
    for v in words(3):
        for j in (4, 5):
            direct = centered(v + '0'*(j-4))[::-1]
            assert rows(v)[j] == direct[:len(rows(v)[j])]
        for j in range(13, K+1):
            assert rows(v)[j][:j] == stable[:j]
        # First disagreement at slot >= 4. Scale the initial difference to 1.
        for i in range(4, K+1):
            state = (ONE, ZERO, ZERO)
            for j in range(i+1, K+1):
                state = step(j, v, state)
                early.add(state[0])
            starts.add(state)
    # First disagreement at slot <= 3. Keep the actual initial sign.
    for w, v in combinations(words(3), 2):
        i = next(k for k, (a, b) in enumerate(zip(w, v), 1) if a != b)
        for j in range(5, K+1):
            early.add(diff(w, v, i, j))
        starts.add(tuple(diff(w, v, i, K-r) for r in range(3)))
    assert (ONE, ZERO, ZERO) in starts  # also covers i > 16
    return early, starts


def close(starts):
    pending = starts.copy()
    seen, late = set(), set()
    while pending:
        state = pending.pop()
        if state in seen:
            continue
        seen.add(state)
        nxt = step(K+1, '000', state)
        late.add(nxt[0])
        pending.add(nxt)
    return late, seen


def models(bound):
    """All (1-u)^a H(u) with H(0)=1, H(1) nonzero and deg H <= bound."""
    factor = (1, 2) + ZERO[2:]
    result = set()
    for tail in product(range(3), repeat=bound):
        h = (1,) + tail + ZERO[bound+1:]
        if sum(h) % 3 == 0:
            continue
        f = h
        for _ in range(27):
            result.add(f)
            f = mul(factor, f)
        assert f == h
    return result


def test():
    early, starts = initial()
    late, seen = close(starts)
    counts = len(early), len(starts), len(seen), len(late)
    print('Early readings, initial states, closed states, later readings', counts)
    assert counts == (5299, 484, 26610, 25811)
    readings = early | late
    assert all(f[0] for f in readings)
    monic = {tuple((f[0]*x) % 3 for x in f) for f in readings}
    short = models(5)
    assert monic.isdisjoint(short)
    boundary = monic & models(6)
    assert (len(monic), len(short), len(boundary)) == (17453, 4374, 8)
    print(f'{len(monic)} normalized readings, {len(short)} excluded models, '
          f'{len(boundary)} degree-six matches')
    print('PASS: residual degree in t >= 12 for every n >= 5')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Please enable assertions.')
    test()
