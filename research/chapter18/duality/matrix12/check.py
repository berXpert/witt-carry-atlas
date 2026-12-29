"""D12. Ghost, polynomial and elimination helpers adapted from D11."""
from functools import lru_cache
from random import Random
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


def direct(r, lengths, floors):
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
                start = floors[col]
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


points = {}
for i,j in product(first, second):
    p = clip(first[i], second[j])
    assert valid(p)
    points.setdefault(p, []).append((i,j))

maxima = [p for p in points if not any(p != q and le(p[0]+p[1], q[0]+q[1]) for q in points)]

assert len(maxima) == 1068


@lru_cache(None)
def capacity(r, a):
    return max((d for row, d in (first, second)[r].values() if le(a, row)), default=-1)


def gap(a, b):
    return max(x-y for x, y in zip(a, b))


@lru_cache(None)
def feasible(a, b):
    return (capacity(0, a) >= max(1, gap(a, b)) and
            capacity(1, b) >= max(0, gap(b, a)))


def lower(a, i):
    return tuple(x-int(i == j) for j, x in enumerate(a))


stats = Counter()
repairs = Counter()
witnesses = {}
for p in maxima:
    assert feasible(*p)
    for r in (0, 1):
        a, b = p[r], p[1-r]
        h = capacity(1-r, b)
        for i in I:
            if not a[i]:
                continue
            short = lower(a, i)
            bad = not feasible(short, b) if r == 0 else not feasible(b, short)
            assert bad == (b[i]-a[i] == h)
            stats[r, bad] += 1
            if not bad:
                continue
            good = []
            for j in I:
                if short[j]:
                    z = lower(short, j)
                    assert not (feasible(z, b) if r == 0 else feasible(b, z))
                if b[j]:
                    y = lower(b, j)
                    ok = feasible(short, y) if r == 0 else feasible(y, short)
                    if j == i:
                        assert ok
                    else:
                        assert ok == (capacity(1-r, y) == L and
                                      capacity(r, short) >= gap(short, y))
                    if ok:
                        good.append(j)
            repairs[r, len(good)] += 1
            witnesses.setdefault(len(good), (p, r+1, i, good))

print("first steps", sorted(stats.items()))
print("repair counts", sorted(repairs.items()))
for n, w in sorted(witnesses.items()):
    print(n, w)

a, b = (100,100,85,0,0,0), (16,16,1,0,0,0)
assert feasible(a,b) and not feasible(a,lower(b,0))
print("interior repairs", [j for j in range(3) if feasible(lower(a,j),lower(b,0))])


# Independent row solver. Each determinant uses exact polynomial lifts.
def determinant(rows):
    if len(rows) == 1:
        return rows[0][0]
    if len(rows) == 2:
        return det(*rows)
    return sub(mul(rows[0][0], det(rows[1][1:], rows[2][1:])),
               sub(mul(rows[0][1], det(rows[1][::2], rows[2][::2])),
                   mul(rows[0][2], det(rows[1][:2], rows[2][:2]))))


@lru_cache(None)
def minors(r, pivot):
    data = {}
    for i in set(I)-{pivot}:
        row = minus(X[i], X[pivot])+[sub(T[i][r], T[pivot][r])]
        data[i] = [v+[0]*(2*L) for v in row]
    values = []
    for k in (1, 2, 3):
        for support in combinations(sorted(data), k):
            for cols in combinations(range(3), k):
                d = determinant([[data[i][j] for j in cols] for i in support])
                val = next((i for i, c in enumerate(d) if c), 3*L)
                values.append((support, cols, val))
    return values


@lru_cache(None)
def solves(r, lengths, floors):
    pivot = lengths.index(max(lengths))
    left = right = 0
    for support, cols, val in minors(r, pivot):
        score = sum(lengths[i] for i in support)-val-sum(floors[j] for j in cols if j < 2)
        if 2 in cols:
            right = max(right, score)
        else:
            left = max(left, score)
    return right <= left


def floors(r, targets, inputs):
    return tuple(max(int(r == 0 and col == 1), gap(targets, inputs[col])) for col in (0, 1))


def independent(inputs, targets):
    return all(solves(r, row, floors(r, row, inputs)) for r, row in enumerate(targets))


# Check the minor solver on every matched maximum and first reduction.
total = 0
for p in maxima:
    assert independent(p, p)
    for r in (0,1):
        for i in I:
            q = list(p)
            q[r] = lower(p[r], i)
            assert independent(q, q) == feasible(*q)
            total += 1
print("independent minors vs D11", len(maxima)+total)

rng = Random(18)
systems = Counter()
for r in (0, 1):
    for _ in range(80):
        target = tuple(rng.randrange(77, 91) for i in I)
        inputs = [list(target), list(target)]
        inputs[r][rng.randrange(6)] -= rng.choice((0,0,0,1,2))
        inputs[1-r][rng.randrange(6)] = rng.choice((0,3,7,45))
        f = floors(r, target, inputs)
        ok = solves(r, target, f)
        assert direct(r, target, f) == ok
        systems[r, f[r]>0, ok] += 1
print("direct", sorted(systems.items()))

p = (a, b)
q = (a, lower(b, 0))
assert independent(p, q) and not independent(q, p)
for j in range(3):
    t = (lower(a, j), q[1])
    assert independent(t, t) == feasible(*t)

# A nontrivial positive example with a required nonunit diagonal.
request = (90,90,0,0,0,0)
available = ((89,89,0,0,0,0),request)
f = floors(0, request, available)
assert f == (1,1) and solves(0,request,f) and direct(0,request,f)
print("nonunit example 01", f, "pass")
