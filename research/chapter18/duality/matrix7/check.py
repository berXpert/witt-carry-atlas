"""D7: formal low rows and exact fitting on actual word differences."""
from itertools import product, combinations
from collections import Counter
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("enable assertions")


def read(w, n):
    output = check_output([sys.argv[1]], input=f"{w} {n-1} 2\n", text=True)
    a, b = output.split()
    assert len(a) == len(b) == n and set(a+b) <= set('012')
    return list(map(int, a))


def first(v):
    return next(((i, c) for i, c in enumerate(v) if c and i % 3), None)


words = ["0"*z+"2111"+e+"212211" for e in "12" for z in range(3)]
Y = [read(w+'2', 2106) for w in words]
X = [read(w+'21', 3564) for w in words]
T = [read(w+'212', 5022) for w in words]
assert all(first(x) == (2431, 1) for x in X)
assert all(first(t) == (3889, 2) for t in T)

for i, y in enumerate(Y):
    print(i, words[i], y[1216:1218], y[1219:1221], (y[1220]-y[1219]) % 3)


def contrast(c, rows):
    return [sum(a*x for a, x in zip(c, row)) % 3 for row in zip(*rows)]


starts = Counter()
for c in product(range(3), repeat=6):
    if sum(c) % 3 or next((a for a in c if a), 0) != 1:
        continue
    j, r = first(contrast(c, X))
    assert first(contrast(c, T)) == (j+1458, 3-r)
    starts[j] += 1
print("contrasts", sorted(starts.items()))


# Coefficient equations, using disjoint bitsets for 1 and 2.
def plus(a, b):
    x, y = a
    p, q = b
    return ((x & ~(p | q)) | (p & ~(x | y)) | (y & q),
            (y & ~(p | q)) | (q & ~(x | y)) | (x & p))


def insert(pivots, row):
    while row[0] | row[1]:
        v = row[0] | row[1]
        pivot = v & -v
        if pivot == 1 << 756:
            return False
        if row[1] & pivot:
            row = row[::-1]
        if pivot not in pivots:
            pivots[pivot] = row
            break
        row = plus(row, pivots[pivot][::-1])
    return True


def equations(i, j):
    lanes = [(0, 0), (0, 0)]
    for k in range(378):
        for r in (0, 1):
            h = 2431+3*k+r
            c = (X[i][h]-X[j][h]) % 3
            lanes[r] = tuple((b << 1) | (c == e) for b, e in zip(lanes[r], (1, 2)))
        for r in (0, 1):
            n = 3889+3*k+r
            c = (T[i][n]-T[j][n]) % 3
            rhs = tuple((c == e) << 756 for e in (1, 2))
            matrix = tuple(x | y << 378 for x, y in zip(*lanes))
            yield n, r, plus(lanes[r], rhs), plus(matrix, rhs)


def fit(ids, matrix):
    rows = [{}, {}]
    if matrix:
        rows[0][1 << 378] = (1 << 378, 0)
    for eqs in zip(*(equations(i, ids[0]) for i in ids[1:])):
        for n, r, scalar, full in eqs:
            if not insert(rows[r if matrix else 0], full if matrix else scalar):
                return n
    return None


for m in (False, True):
    for size in (2, 3, 4, 5, 6):
        tests = {''.join(map(str, ids)): fit(ids, m) for ids in combinations(range(6), size)}
        print("matrix" if m else "scalar", size, tests)


# Short polynomial certificates, independent of the bitset elimination.
def sub(a, b):
    return [(x-y) % 3 for x, y in zip(a, b)]


def mul(a, b):
    out = [0]*len(a)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[:len(a)-i]):
                out[i+j] += x*y
    return [x % 3 for x in out]


def det(a, b):
    return sub(mul(a[0], b[1]), mul(a[1], b[0]))


def head(a):
    return next(((i, x) for i, x in enumerate(a) if x), None)


def split(row, n):
    return [row[n+1::3], row[n+2::3]]


def diffs(ids, rows, n):
    return [split(sub(rows[i], rows[ids[0]]), n) for i in ids[1:]]


for ids in ((0, 1), (0, 1, 2, 4), (1, 2, 4, 5)):
    a, b = diffs(ids, X, 2430), diffs(ids, T, 3888)
    if len(ids) == 2:
        print(ids, "scalar determinant", head(det(a[0], b[0])))
    else:
        s = [det(a[i-2], a[i-1]) for i in range(3)]
        k = min(head(p)[0] for p in s)
        print(ids, "determinants", [head(p) for p in s])
        for rows in (a, b):
            out = []
            for j in range(2):
                products = [mul(p[k:]+[0]*k, v[j]) for p, v in zip(s, rows)]
                out.append(head([sum(t) % 3 for t in zip(*products)]))
            print("input" if rows is a else "output", out)


# Multiply the D5 error by the unit det(A), avoiding division.
inputs = [split(y, 1215) for y in Y]
outputs = [split([(-v) % 3 for v in mul(x[:3564], y+[0]*1458)], 2673)
           for x, y in zip(X, Y)]
unit = det(inputs[0], inputs[1])
print("D5 denominator", head(unit))
for i in (1, 2, 4, 5):
    s = det(inputs[i], inputs[1])
    t = det(inputs[0], inputs[i])
    for r in (0, 1):
        err = sub(sub(mul(outputs[i][r], unit), mul(outputs[0][r], s)), mul(outputs[1][r], t))
        print("weighted error", i, r+1, head(err), err[245:248])

# Reuse the second D6 relation verbatim, in subset order.
from pathlib import Path
d6 = (Path(__file__).resolve().parents[1] / "matrix6/expected.txt").read_text()
ds = [list(map(int, line.split()[2]))+[0]*135 for line in d6.splitlines()
      if line.startswith("relation ")][-4:]
assert all(len(d) == 297 for d in ds)
for rows in (inputs, outputs):
    sums = []
    for r in (0, 1):
        terms = [mul(rows[i][r], d) for i, d in zip((1, 2, 4, 5), ds)]
        sums.append(head([sum(c) % 3 for c in zip(*terms)]))
    print("D6 1245", sums)
    if rows is inputs:
        assert sums == [None, None]
    else:
        assert sums[1] == (246, (2*ds[1][0]+ds[2][0]) % 3) and sums[1][1] == 2
        assert sums[0] is None or sums[0][0] > 246
