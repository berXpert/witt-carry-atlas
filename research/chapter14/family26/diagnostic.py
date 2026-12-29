"""Exploratory C14.178 comparison on the four finite panels."""
from ast import literal_eval
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("assertions required")

views = list(combinations(range(6), 4))
patterns = list(product((0, 1), repeat=4))


def scores(t):
    k = [bool(t[i])+bool(t[5-i]) for i in range(3)]
    h = k.count(2)
    s = sum(k)
    F = 4-4*(h == 1)+36*(s == 0)
    D = F+20*(s == 1)+8*(s == 2 and not h)
    A = B = U = V = 0
    for I in views:
        pairs = [i for i in range(3) if i in I and 5-i in I]
        if len(pairs) == 2:
            i, j = pairs
            U += {(0,0):8, (0,2):8, (1,2):8, (1,1):1}.get(tuple(sorted((k[i],k[j]))),0)
            if k[i] == k[j]:
                A += (300, 9, 48)[k[i]]
        else:
            i, = pairs
            singles = sum(bool(t[j]) for j in I if j not in (i, 5-i))
            V += {(0,1):14, (1,1):14, (2,0):14, (0,2):8, (2,2):8}.get((k[i],singles),0)
            B += {(0,0):108, (1,0):108, (2,1):48, (1,2):48}.get((k[i], singles), 0)
    G = (Q(A,3)+Q(B,12)-8)/10
    assert G >= F
    R = Q(U,3)+Q(V,12)
    assert R <= 8+14*(h == 1)
    return D, G, h == 1, R


def max_tv(data):
    def tv(I):
        counts = Counter(tuple(int(bool(t[i])) for i in I) for t in data)
        return sum(abs(Q(counts[p],len(data))-Q(2**sum(p),81)) for p in patterns)/2
    return max(map(tv, views))


def orbit(t):
    return sum(t), sum(t[i]*t[5-i] for i in range(3))


bits = list(product(range(2), repeat=6))
assert sum(2**sum(t)*scores(t)[3] for t in bits) == 7560
weights = {(0,0):1, (2,0):80, (3,0):32, (4,2):24, (5,2):152, (6,3):8}
sizes = Counter(map(orbit,bits))
law = {t:Q(weights.get(orbit(t),0),297*sizes[orbit(t)]) for t in bits}
assert sum(law.values()) == 1
assert all(not scores(t)[2] and scores(t)[3]==8 for t in bits if law[t])
for I in views:
    counts = Counter()
    for t in bits:
        counts[tuple(t[i] for i in I)] += law[t]
    assert sum(abs(counts[p]-Q(2**sum(p),81)) for p in patterns)/2 == Q(32,297)

root = Path(__file__).resolve().parent.parent
print("panel rows sumD sumG single_matching sumR maxTV")
pool = []
for panel in (23,24,25,26,None):
    if panel:
        path = root / f"family{max(24,panel)}" / "entries.txt"
        data = [t for i,*_,t in map(literal_eval,path.read_text().splitlines()) if i == panel]
        pool.extend(data)
    else:
        data = pool
    print(panel or "pooled",len(data),*map(sum,zip(*map(scores,data))),max_tv(data))
