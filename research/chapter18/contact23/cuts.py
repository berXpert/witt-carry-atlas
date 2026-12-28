"""Reverse pullback with a budget of two failures to gain T."""
import sys
sys.path.insert(0,'../blocks')
from predict import row_back
from itertools import product

if not __debug__:
    raise RuntimeError('enable assertions')

pairs = tuple(product((1, 2), repeat=2))
suffix = ((1,1), (2,1), (1,2), (1,2), (1,2), (2,2))
start = {(s, 0, (1,s,0,0), (s,2,0,0)) for s in (1,2)}


def step(states, digits):
    out = set()
    for z, loss, u, v in states:
        for a, b in digits:
            U, V = row_back(dict(enumerate(u)), dict(enumerate(v)), a, b, z, 2)
            gain = min(U.keys() | V.keys())
            assert gain == int(u[0] == 0)
            cost = loss+1-gain
            if cost > 2:
                continue
            assert max(U.keys() | V.keys())-gain <= 1+cost
            def strip(row):
                return tuple(row.get(i+gain,0) for i in range(4))
            out.add(((z+a)%3, cost, strip(U), strip(V)))
    return out


def fixed(states, word):
    for p in reversed(word):
        states = step(states, [p])
    return states


def accepts(states):
    return {(loss,u,v) for z,loss,u,v in states if z == 1 and
            u[0] == 0 and u[1] == v[0] and (u[2]+v[2]-u[3])%3 == 0}


for i in range(7):
    initial = fixed(start, suffix[i:])
    assert accepts(fixed(initial, suffix[:i]))
    seen = set()
    front = step(initial, pairs)
    while front:
        seen.update(front)
        front = step(front, pairs) - seen
    good = accepts(fixed(seen, suffix[:i]))
    assert bool(good) == (i == 0)
    print(i, len(seen), len(good), sorted(good)[:3])

states = start
seen_at = {}
n = 0
while frozenset(states) not in seen_at:
    seen_at[frozenset(states)] = n
    good = accepts(fixed(states, suffix[:1]))
    assert bool(good) == (n == 5)
    print('length', n+1, len(states), len(good))
    states = step(states, pairs)
    n += 1
print('repeat at', n+1, 'from', seen_at[frozenset(states)]+1)
assert (n, seen_at[frozenset(states)]) == (10, 8)
