"""D10 independent cuts. Polynomial operations and triple fits adapted from D8."""
from itertools import combinations
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

L = 378
H = 3*L
words = ["0"*z+"2111"+e+"212211" for e in "12" for z in range(3)]


def read(word, n):
    a, b = check_output([sys.argv[1]], input=f"{word} {n-1} 2\n", text=True).split()
    assert len(a) == len(b) == n and set(a+b) <= set("012")
    v = list(map(int, a))
    assert not any(c for i, c in enumerate(v[:-H]) if i % 3)
    return v[-H:]


def mul(a, b):
    n = len(a)
    assert len(b) == n and 4*n < 65536
    def pack(row):
        return int.from_bytes(b"".join(x.to_bytes(2, "little") for x in row), "little")
    raw = ((pack(a)*pack(b)) & ((1 << (16*n))-1)).to_bytes(2*n, "little")
    return [(raw[i]+256*raw[i+1]) % 3 for i in range(0, 2*n, 2)]


def sub(a, b):
    return [(x-y) % 3 for x, y in zip(a, b)]


def minus(a, b):
    return [sub(x, y) for x, y in zip(a, b)]


def det(a, b):
    return sub(mul(a[0], b[1]), mul(a[1], b[0]))


def head(v):
    return next((i, c) for i, c in enumerate(v) if c)


def divide(a, d):
    k, c = head(d)
    assert not any(a[:k])
    out = []
    for i in range(k, L):
        out.append(c*(a[i]-sum(x*d[i-j] for j, x in enumerate(out))) % 3)
    assert mul(out+[0]*k, d) == a
    return out+[0]*k


def label(ids):
    return "".join(map(str, ids))


def triangle(x, y, ids):
    i, j, k = ids
    a, b = minus(x[j], x[i]), minus(x[k], x[i])
    r, s = minus(y[j], y[i]), minus(y[k], y[i])
    d = det(a, b)
    h = head(d)[0]
    m = [[divide(sub(mul(c, b[1]), mul(e, a[1])), d),
          divide(sub(mul(e, a[0]), mul(c, b[0])), d)] for c, e in zip(r, s)]
    assert m[0][1][0] == 0
    for v, w in ((a, r), (b, s)):
        assert all(not any(row[:L-h]) for row in minus(w, apply(m, v)))
    return h, m


def apply(m, v):
    return [[(x+y) % 3 for x, y in zip(mul(a, v[0]), mul(b, v[1]))] for a, b in m]


def split(v):
    return [v[1::3], v[2::3]]



X = [split(read(w+"21", 3564)) for w in words]
T = [split(read(w+"212", 5022)) for w in words]
I = tuple(range(6))
tri = list(combinations(I, 3))
fits = {t: triangle(X, T, t) for t in tri}
orders = {t:k for t, (k, m) in fits.items()}
boxes = [{}, {}]
for t, (k, m) in fits.items():
    rows = [[L]*6 for _ in range(2)]
    pivot = t[0]
    for i in set(I)-set(t):
        residual = minus(minus(T[i], T[pivot]), apply(m, minus(X[i], X[pivot])))
        for r in (0, 1):
            n = head(residual[r])[0]
            assert n < L-k
            rows[r][i] = n
    print(label(t), "order", k, "off-diagonal", head(m[0][1])[0], head(m[1][0])[0],
          "limits", *rows)
    for r in (0, 1):
        boxes[r][t] = tuple(rows[r])

for r in (0, 1):
    for t in tri:
        assert {u for u in tri if all(a <= b for a, b in zip(boxes[r][t], boxes[r][u]))} == {t}
    print("row", r+1, "limits", sorted({n for row in boxes[r].values() for n in row}))


def accepted(r, lengths):
    return {t for t in tri if all(a <= b for a, b in zip(lengths, boxes[r][t]))}


def weighted(lengths):
    scores = {t:orders[t]-sum(lengths[i] for i in t) for t in tri}
    return {t for t in tri if scores[t] == min(scores.values())}


for q in combinations(I, 4):
    ts = list(combinations(q, 3))
    h = min(orders[t] for t in ts)
    ns = []
    for r in (0, 1):
        values = {boxes[r][t][next(iter(set(q)-set(t)))]+orders[t]-h for t in ts}
        assert len(values) == 1
        ns.append(values.pop())
    print(label(q), "primitive orders", *ns)

print("maximal pairs", len(tri)**2, "common", sum(a == b for a in tri for b in tri))
Q = (0, 1, 2, 4)
ts = {i:tuple(j for j in Q if j != i) for i in Q}


def example(first, second):
    return tuple(tuple(boxes[r][ts[i]][i]+int(i != omit) if i in Q else 81-r
                       for i in I) for r, omit in enumerate((first, second)))


for a in Q:
    for b in Q:
        pair = example(a, b)
        for r, i in enumerate((a, b)):
            assert weighted(pair[r]) == {ts[i]}
        shared = accepted(0, pair[0]) & accepted(1, pair[1])
        assert bool(shared) == (a == b)


def plus(a, b):
    # Bitsets of ones and twos, zero implicit.
    x, y = a
    p, q = b
    return ((x & ~(p | q)) | (p & ~(x | y)) | (y & q),
            (y & ~(p | q)) | (q & ~(x | y)) | (x & p))


def direct(r, lengths, off):
    # Independent affine coefficient system. Use an anchor with
    # longest requested row and eliminate the constant translation.
    pivot = lengths.index(max(lengths))
    basis = {}
    for i in I:
        if i == pivot:
            continue
        v = minus(X[i], X[pivot])
        out = sub(T[i][r], T[pivot][r])
        for j in range(lengths[i]):
            x, y = 0, 0
            for col in (0, 1):
                start = 0 if r == col else off
                for d in range(start, j+1):
                    c = v[col][j-d]
                    if c == 1:
                        x |= 1 << (col*L+d)
                    if c == 2:
                        y |= 1 << (col*L+d)
            x |= (out[j] == 1) << (2*L)
            y |= (out[j] == 2) << (2*L)
            while x | y:
                key = (x | y) & -(x | y)
                if key == 1 << (2*L):
                    return False
                if y & key:
                    x, y = y, x
                if key not in basis:
                    basis[key] = y, x
                    break
                x, y = plus((x, y), basis[key])
    return True


for r, lengths in enumerate(example(1, 4)):
    choices = accepted(r, lengths)
    print("row", r+1, lengths, "full fits", sorted(map(label, choices)))
    assert direct(r, lengths, (2, 0)[r])
    bumped = list(lengths)
    bumped[(1, 4)[r]] += 1
    assert not direct(r, bumped, 1-r)
    # Shortening both rows preserves the gap, removes the fit obstruction,
    # and leaves the weighted minimizers unchanged.
    short = tuple(v-10 for v in lengths)
    assert weighted(short) == weighted(lengths) and accepted(r, short) == set(tri)

for r in (0, 1):
    threshold = min(head(m[r][1-r])[0] for k, m in fits.values())
    assert threshold == (82, 78)[r]
    lengths = tuple(378 if i in (0, 2, 5) else 0 for i in I)
    assert direct(r, lengths, threshold)
    assert not direct(r, lengths, threshold+1)
    print("row", r+1, "sharp matched gap", threshold)
