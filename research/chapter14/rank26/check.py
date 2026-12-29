"""Exact C14.178 certificates. Run with Python 3.9+ and assertions enabled."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

if not __debug__:
    raise RuntimeError("assertions required")

# Inputs are in lexicographic upper-triangle order a,b,c,d,e,f.
pairs = ((0, 5), (1, 4), (2, 3))
views = list(combinations(range(6), 4))


def orbit(mask):
    return sum(mask), sum(mask[i] * mask[j] for i, j in pairs)


def view(mask, indices):
    whole = [p for p in pairs if set(p) <= set(indices)]
    occ = sorted(mask[i] + mask[j] for i, j in whole)
    if len(whole) == 2:
        return 0, tuple(occ)
    assert len(whole) == 1
    return 1, (occ[0], sum(mask[i] for i in indices) - occ[0])


def score(mask, table):
    totals = [0, 0]
    counts = [0, 0]
    for v in views:
        t, k = view(mask, v)
        totals[t] += table[t].get(k, 0)
        counts[t] += 1
    assert counts == [3, 12]
    return Q(totals[0], 3) + Q(totals[1], 12)


d = ({(0, 0): 12, (0, 1): 4, (1, 2): 2},
     {(0, 0): 32, (1, 0): 32, (2, 1): 12, (2, 2): 8})
g = ({(0, 0): 300, (1, 1): 9, (2, 2): 48},
     {(0, 0): 108, (1, 0): 108, (2, 1): 48, (1, 2): 48})
F, D, G, L = {}, {}, {}, Counter()
for trits in product(range(3), repeat=6):
    mask = tuple(int(x != 0) for x in trits)
    a, b, c, e1, e2, f = trits
    lines = 4 * ((a*f - b*e2 + c*e1) % 3 == 0) + 36 * (not any(mask))
    L[mask] = max(L[mask], lines)
masks = list(product(range(2), repeat=6))
sizes = Counter(map(orbit, masks))
for m in masks:
    s, h = orbit(m)
    F[m] = 4 - 4*(h == 1) + 36*(s == 0)
    D[m] = score(m, d) - 4
    G[m] = (score(m, g) - 8) / 10
    assert L[m] == F[m]
    assert D[m] == 40-16*s+4*comb(s, 2)-12*h+8*h*(s-2)-4*comb(s, 4)
    assert D[m] == F[m] + 20*(s == 1) + 8*((s, h) == (2, 0))
    assert 10*(G[m]-F[m]) == {(1, 0): 124, (2, 1): 92, (4, 1): 19}.get((s, h), 0)


def distance(p):
    assert sum(p.values()) == 1 and min(p.values()) >= 0
    distances = []
    for v in views:
        marginal = Counter()
        for m in masks:
            marginal[tuple(m[i] for i in v)] += p[m]
        distances.append(sum(abs(marginal[t] - Q(2**sum(t), 81))
                             for t in product(range(2), repeat=4)) / 2)
    return max(distances)


def mean(p, cost):
    return sum(p[m] * cost[m] for m in masks)


uniform = {m: Q(2**sum(m), 729) for m in masks}
center = {m: Q((9, 0, 0, 18, 0, 54, 36)[sum(m)], 729) for m in masks}
assert distance(center) == distance(uniform) == 0
assert mean(center, F) == Q(88, 27)
print("Orbit order", sorted(sizes))
for name, table, scale, cost, target, masses, total, radius in [
    ("D", d, 1, D, D, [47, 15, 0, 0, 332, 498, 0, 0, 807, 83], 1782, Q(5, 297)),
    ("G", g, 10, G, F, [84, 0, 0, 0, 544, 756, 0, 15, 1224, 131], 2754, Q(25, 1377))
]:
    assert mean(uniform, cost) == mean(center, cost) == Q(88, 27)
    assert all(min(t.values()) >= 0 for t in table)
    slope = Q(sum(max(t.values()) for t in table), scale)
    assert Q(88, 27) + slope*radius == 4
    weights = dict(zip(sorted(sizes), masses))
    law = {m: Q(weights[orbit(m)], total*sizes[orbit(m)]) for m in masks}
    assert distance(law) == radius and mean(law, cost) == mean(law, target) == 4
    print(name, "slope", slope, "radius", radius, "boundary mean F", mean(law, F))
