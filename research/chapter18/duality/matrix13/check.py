"""D13. Ghost, polynomial and solver helpers adapted from D12."""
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



def alternatives(r):
    data = (first, second)[r]
    obtained, possible = {}, set()
    for t in tri:
        h = data[t][1]
        threshold = {i:data[tuple(j for j in t if j != i)][0][i]+1 for i in t}
        for i in I:
            for extras in product((0,1), repeat=3):
                b = [0]*6
                for j, e in zip(t, extras):
                    b[j] = threshold[j]+e
                b[i] = max(h+1, b[i])
                b = tuple(b)
                if capacity(r,b) != h:
                    continue
                a = tuple(max(v-h,0) for v in b)
                if capacity(1-r,a) != L:
                    continue
                sub = lower(a,i)
                good = tuple(j for j in t if j != i and capacity(r,lower(b,j))==L)
                obtained.setdefault((i,good), (a,b))
                for k in range(len(good)+1):
                    possible.update((i,c) for c in combinations(good,k))
    for (i,good), (a,b) in obtained.items():
        def ok(x, y):
            return feasible(y,x) if r == 0 else feasible(x,y)
        assert ok(a,b) and not ok(lower(a,i),b)
        assert {j for j in I if b[j] and ok(lower(a,i),lower(b,j))} == {i,*good}
    count = Counter(len(g) for i,g in obtained)
    assert [count[j] for j in range(4)] == [6,30,60,(4,54)[r]]
    special = []
    for t in tri:
        h = data[t][1]
        for i in set(I)-set(t):
            b = [0]*6
            b[i] = h+1
            for j in t:
                b[j] = 1+data[tuple(k for k in t if k != j)][0][j]
            b = tuple(b)
            passes = capacity(r,b) == h and all(capacity(r,lower(b,j)) == L for j in t)
            assert passes == ((i,t) in obtained)
            if passes == (r == 0):
                special.append(str(i)+":"+label(t))
    print("failing row",r+1,"patterns",sorted(count.items()))
    print("four repairs", "include" if r == 0 else "exclude", sorted(special))
    for size in range(4):
        print(next((k,v) for k,v in obtained.items() if len(k[1])==size))


for r in (0,1):
    alternatives(r)


@lru_cache(None)
def table(r,pivot):
    return {(rows,cols):v for rows,cols,v in minors(r,pivot)}


def greedy(r, lengths, d):
    anchor = lengths.index(max(lengths))
    # 6 and 7 are the two virtual equations.
    rows = [i for i in I if i != anchor and lengths[i]]+[6,7]
    lens = lengths+(0,0)
    values = table(r,anchor)
    def score(indices, cols):
        real = tuple(sorted(i for i in indices if i < 6))
        forced = {i-6 for i in indices if i >= 6}
        if not forced.issubset(cols):
            return -10000
        keep = tuple(c for c in cols if c not in forced)
        order = values[real, keep] if real else 0
        return sum(lens[i] for i in real)-order-sum(d[c] for c in keep if c < 2)

    i = max(rows, key=lambda a:max(score([a],[c]) for c in (0,1)))
    j = max((a for a in rows if a != i), key=lambda a:score([i,a],[0,1]))
    best = score([i,j],[0,1])
    assert best == max(score(t,[0,1]) for t in combinations(rows,2))
    ok = all(score([i,j,a],[0,1,2]) <= best for a in rows if a not in (i,j))
    return ok, int(i<6)+int(j<6)


rng = Random(13)
cases = Counter()
for r in (0,1):
    for idx in range(120):
        lengths = tuple(rng.randrange(74,94) for _ in I)
        inputs = tuple(tuple(max(0,x-rng.choice(g)) for x in lengths)
                       for g in ((0,0,1,2),(0,7,80,90)))
        if idx % 4 == 0:
            inputs = (lengths,lengths)
        if idx % 4 == 1:
            inputs = ((0,)*6, lengths)
        if idx % 4 == 2:
            inputs = ((0,)*6, (0,)*6)
        d = floors(r,lengths,inputs)
        ok, kind = greedy(r,lengths,d)
        assert ok == solves(r,lengths,d) == direct(r,lengths,d)
        cases[kind,ok] += 1
    for size in range(7):
        lengths = tuple(0 if i>=size else 378 for i in I)
        d = floors(r,lengths,(lengths,lengths))
        ok, kind = greedy(r,lengths,d)
        assert ok == solves(r,lengths,d)
        cases[kind,ok] += 1
print("real pivots and result", sorted(cases.items()))
