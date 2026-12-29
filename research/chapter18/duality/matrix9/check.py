"""D9 simultaneous extension on the six actual D8 histories."""
from ast import literal_eval
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

ids = tuple(range(6))
tri = list(combinations(ids, 3))
quads = list(combinations(ids, 4))


def label(t):
    return "".join(map(str, t))


# D8 gives the triangle orders, primitive degrees and full-fit errors.
lines = (Path(__file__).resolve().parents[1] / "matrix8/expected.txt").read_text().splitlines()
orders = literal_eval(lines[0].removeprefix("orders "))
k = {t: orders[label(t)] for t in tri}
boxes = {t: [5022]*6 for t in tri}
n = {}
for q, row in zip(quads, lines[1:16]):
    name, first, data = row.split(" ", 2)
    assert name == label(q)
    n[q] = int(first)
    h = min(k[t] for t in combinations(q, 3))
    for i, (order, e, trit) in zip(q, literal_eval(data)):
        t = tuple(j for j in q if j != i)
        assert trit in (1, 2) and order == k[t] and e == n[q]-3*(order-h)
        boxes[t][i] = e


def fits(t, cuts):
    return all(a <= b for a, b in zip(cuts, boxes[t]))


def circuit(cuts):
    return all(any(cuts[i] <= boxes[tuple(j for j in q if j != i)][i] for i in q)
               for q in quads)


def basis(cuts):
    # Number of noncube slots at or above 3888.
    sizes = [v-3888-(v-3888+2)//3 for v in cuts]
    return min(tri, key=lambda t: 2*k[t]-sum(sizes[i] for i in t))


def deadlines(t):
    out = [n[tuple(sorted(t+(i,)))] if i not in t else 0 for i in ids]
    return tuple(v or max(out) for v in out)


for s in (4, 5, 6):
    count = Counter()
    for subset in combinations(ids, s):
        fresh = min(n[q] for q in combinations(subset, 4))
        best = max(min(boxes[t][i] for i in subset) for t in combinations(subset, 3))
        assert fresh == best
        count[best] += 1
    print("uniform", s, sorted(count.items()))
print("individual optimum for every addition",
      [label(t) for t in tri if all(boxes[t][i] == n[tuple(sorted(t+(i,)))] for i in ids if i not in t)])
print("simultaneously feasible deadlines", [label(t) for t in tri if circuit(deadlines(t))])
print("full fixed simultaneous", sorted(Counter(min(v) for v in boxes.values()).items()))
for t in tri:
    print(label(t), boxes[t], deadlines(t), label(basis(deadlines(t))), circuit(deadlines(t)))

# Independent coefficient equations. Anchor at a point of largest cut.
def read(w, cut):
    a, b = check_output([sys.argv[1]], input=f"{w} {cut-1} 2\n", text=True).split()
    assert len(a) == len(b) == cut and set(a+b) <= set("012")
    row = list(map(int, a))
    assert not any(c for i, c in enumerate(row[:-1134]) if i % 3)
    return row[-1134:]


words = ["0"*z+"2111"+e+"212211" for e in "12" for z in range(3)]
x = [read(w+"21", 3564) for w in words]
y = [read(w+"212", 5022) for w in words]


def plus(a, b):
    v, w = a
    p, q = b
    return ((v & ~(p | q)) | (p & ~(v | w)) | (w & q),
            (w & ~(p | q)) | (q & ~(v | w)) | (v & p))


def consistent(cuts):
    base = cuts.index(max(cuts))
    pivots = [{1 << 378: (1 << 378, 0)}, {}]
    for i in ids:
        if i == base:
            continue
        packed = [0, 0]
        for j in range(378):
            for r in (0, 1):
                h = 1+3*j+r
                a = (x[i][h]-x[base][h]) % 3
                for index in (0, 1):
                    pos = 378*r
                    packed[index] = (packed[index] & ~(1 << pos)) | ((a == index+1) << pos)
            for r in (0, 1):
                h = 1+3*j+r
                if 3888+h >= cuts[i]:
                    break
                b = (y[i][h]-y[base][h]) % 3
                v = tuple(packed[index] | ((b == index+1) << 756) for index in (0, 1))
                while v[0] | v[1]:
                    bits = v[0] | v[1]
                    bit = bits & -bits
                    if bit == 1 << 756:
                        return False
                    if bit & v[1]:
                        v = v[::-1]
                    if bit not in pivots[r]:
                        pivots[r][bit] = v
                        break
                    v = plus(v, pivots[r][bit][::-1])
            packed = [v << 1 for v in packed]
    return True


samples = {deadlines(t) for t in tri}
for box in boxes.values():
    for cut in (0, 1):
        samples.add(tuple(min(v, 4146) if v == 5022 else v+cut for v in box))
for cuts in sorted(samples):
    assert consistent(cuts) == circuit(cuts) == fits(basis(cuts), cuts)
print("direct systems", len(samples))

# These representatives separate every interval in the four-point tests.
levels = sorted({v for box in boxes.values() for v in box})
total = good = 0
for cuts in product(levels, repeat=6):
    ok = fits(basis(cuts), cuts)
    assert ok == circuit(cuts)
    good += ok
    total += 1
print("cut levels", levels, "feasible", good, "of", total)
