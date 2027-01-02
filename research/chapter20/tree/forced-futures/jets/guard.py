"""Exact recurrence, no Witt arithmetic or jet approximations."""
from collections import Counter
from itertools import product


def trim(p):
    while p and not p[-1]:
        p.pop()
    return tuple(p)


def quotient(p, a):
    out = []
    last = 0
    for u in p:
        last = (u - a * last) % 3
        out.append(last)
    assert last == 0
    return out


def at(p, z):
    return sum(u * z**i for i, u in enumerate(p)) % 3


def advance(P, Q, b, C, D, a, c):
    h = (b-a) % 3
    if not h and not Q and not D:
        return
    l = a-c*h*h
    e = -(l*C + c*h*D)
    A, B = (C+e) % 3, (D+h*e) % 3
    if not (A or B):
        return
    n = max(len(P), len(Q))
    u = list(P) + [0]*(n+1-len(P))
    v = list(Q) + [0]*(n+1-len(Q))
    for i in reversed(range(n)):
        t = l*u[i] + c*h*v[i]
        u[i+1] = (u[i+1] + t) % 3
        v[i+1] = (v[i+1] + h*t) % 3
    deleted = not at(u, -a) and not at(v, -a)
    assert deleted == ((at(Q, -a) - h*at(P, -a)) % 3 == 0)
    if deleted:
        u, v = quotient(u, a), quotient(v, a)
    before = (at(P, -1)*D - at(Q, -1)*C) % 3
    after = (at(u, -1)*B - at(v, -1)*A) % 3
    assert after == (before if deleted else (1-a)*before % 3)
    return trim(u), trim(v), h, A, B


states = Counter({((1,), (), 1, 0, 1): 1})
for depth in range(1, 10):
    nxt = Counter()
    for s, weight in states.items():
        for a, c in product((1, 2), repeat=2):
            result = advance(*s, a, c)
            if result:
                nxt[result] += weight
    states = nxt
    live = returned = 0
    for (P, Q, b, C, D), weight in states.items():
        ok = (at(P, -1)*D - at(Q, -1)*C) % 3
        if ok:
            live += weight
        if not Q and b and D:
            assert ok
            returned += weight
    print(depth, sum(states.values()), live, returned)
assert sum(states.values()) == 59080 and returned == 586
assert live == 4824
# 0.40526 = 20263 / 50000, so the pair exponent is 20263/25000.
assert 24362**25000 < 3**20263 * 10000**25000
assert 25329**500 < 3**423 * 10000**500
