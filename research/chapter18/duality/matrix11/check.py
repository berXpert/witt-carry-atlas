"""D11 matched cuts. Direct equations adapted from D10. Polynomial operations and triple fits adapted from D8."""
from collections import Counter
from itertools import combinations, product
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
    for r in (0, 1):
        boxes[r][t] = tuple(rows[r])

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





def le(a, b):
    return all(x <= y for x, y in zip(a, b))


def modes(r):
    out = {t: (boxes[r][t], head(m[r][1-r])[0]) for t, (k, m) in fits.items()}
    for i, j in combinations(I, 2):
        dx = sub(X[i][r], X[j][r])
        dy = sub(T[i][r], T[j][r])
        k = head(dx)[0]
        slope = divide(dy, dx)
        limits = [L]*6
        for p in set(I)-{i, j}:
            error = sub(sub(T[p][r], T[i][r]), mul(slope, sub(X[p][r], X[i][r])))
            limits[p] = head(error)[0]
            assert limits[p] < L-k
        out[i, j] = tuple(limits), L
    return out


first, second = modes(0), modes(1)


def clip(m, n):
    a, d = m
    b, e = n
    return (tuple(min(x, y+d) for x, y in zip(a, b)),
            tuple(min(y, x+e) for x, y in zip(a, b)))


def allowed(a, b, modeset):
    gap = max(x-y for x, y in zip(a, b))
    return [t for t, (row, d) in modeset.items() if d >= gap and le(a, row)]


def valid(pair):
    a, b = pair
    return bool(allowed(a,b,first) and allowed(b,a,second))


for r, data in enumerate((first, second)):
    print("row", r+1, "pairs")
    for t,(v,d) in data.items():
        if len(t) == 2:
            print(label(t), *v)

points = {}
for i,j in product(first, second):
    p = clip(first[i], second[j])
    assert valid(p)
    points.setdefault(p, []).append((i,j))

maxima = [p for p in points if not any(p != q and le(p[0]+p[1], q[0]+q[1]) for q in points)]
print("distinct", len(points), "maximal", len(maxima))
print("maximal types", sorted(Counter((len(points[p][0][0]),len(points[p][0][1])) for p in maxima).items()))

assert len(points) == 1225 and len(maxima) == 1068
fallback = ((378, 166, 166, 85, 84, 84), (378, 82, 82, 378, 82, 82))
assert fallback in maxima and allowed(fallback[1], fallback[0], second) == [(0,3)]
print("fallback", fallback, points[fallback])

for r, data in enumerate((first, second)):
    cases = set()
    for t, (limits, d) in data.items():
        # Preserve all distinguishing slots while keeping elimination small.
        a = tuple(min(100, n) for n in limits)
        cases.add((a, d if d < L else 100))
        if len(t) == 3:
            cases.add((a, d+1))
        else:
            j = min(set(I)-set(t))
            cases.add((tuple(n+int(i == j) for i,n in enumerate(a)), 100))
    for t in tri:
        a = tuple(86 if i in t else 0 for i in I)
        cases.add((a, 86))
    cases.add((fallback[r], (84,293)[r]))
    for off in ((82,83) if r == 0 else (78,79)):
        cases.add((tuple(378 if i in (0,2,5) else 0 for i in I), off))
    count = Counter()
    for lengths, off in sorted(cases):
        pred = any(le(lengths, v) and off <= d for v,d in data.values())
        assert pred == direct(r, lengths, off), (r, lengths, off, pred)
        count[pred] += 1
    print("direct row", r+1, "pass", count[True], "fail", count[False])

a = (378,0,378,0,0,378)
b = (296,0,296,0,0,296)
assert valid((a,b)) and not valid((a,(295,0,296,0,0,296)))
print("single-slot loss on 025 confirmed")
