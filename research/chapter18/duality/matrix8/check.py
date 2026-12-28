"""D8 determinant certificates from the six D7 integer-ghost histories."""
from itertools import combinations
from collections import Counter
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


def hit(v):
    return min((3889+r+3*i, c) for r, row in enumerate(v) for i, c in enumerate(row) if c)


def split(v):
    return [v[1::3], v[2::3]]


def test(xx, yy, show=False):
    x, y = list(map(split, xx)), list(map(split, yy))
    fits = {ids: triangle(x, y, ids) for ids in combinations(range(6), 3)}
    if show:
        print("orders", {label(ids): h for ids, (h, _) in fits.items()})
    results = {}
    for ids in combinations(range(6), 4):
        a, b, c = [minus(x[i], x[ids[0]]) for i in ids[1:]]
        d = [det(b, c), det(c, a), det(a, b)]
        h = min(head(row)[0] for row in d)
        terms = [minus(y[i], y[ids[0]]) for i in ids[1:]]
        residual = []
        for r in (0, 1):
            rows = [mul(row, v[r]) for row, v in zip(d, terms)]
            residual.append([sum(col) % 3 for col in zip(*rows)][h:])
        n = hit(residual)[0]
        expected = {"0123":4142, "0345":4142, "1245":4145}.get(label(ids), 4139)
        assert n == expected
        report = []
        for omitted in ids:
            base = tuple(j for j in ids if j != omitted)
            k, m = fits[base]
            v = minus(x[omitted], x[base[0]])
            w = minus(y[omitted], y[base[0]])
            e, sign = hit(minus(w, apply(m, v)))
            assert h <= k and e == n-3*(k-h) and e < 5022-3*k
            report.append((k, e, sign))
            results[ids, omitted] = k, e, sign
        if show:
            print(label(ids), n, report)
    return results


def substitute(v, origin, eps, gap):
    # Substitute f=t*(eps+t^gap) directly in each absolute monomial.
    unit = [eps]+[0]*(H-1)
    unit[gap] = 1
    p = [1]+[0]*(H-1)
    while origin:
        if origin % 2:
            p = mul(p, unit)
        origin //= 2
        unit = mul(unit, unit)
    out = [0]*H
    for i, c in enumerate(v):
        if c:
            for j in range(H-i):
                out[i+j] += c*p[j]
        p = [(eps*x+y) % 3 for x, y in zip(p, [0]*gap+p[:-gap])]
    return [x % 3 for x in out]


X = [read(w+"21", 3564) for w in words]
T = [read(w+"212", 5022) for w in words]
baseline = test(X, T, True)
print("first fixed errors", sorted(Counter(n for _, n, _ in baseline.values()).items()))
for eps, gap in ((1, 1), (2, 1), (1, 3), (2, 3)):
    transformed = test([substitute(v, 2430, eps, gap) for v in X],
                       [substitute(v, 3888, eps, gap) for v in T])
    assert transformed == {key:(k, n, s*pow(eps, n, 3) % 3) for key, (k,n,s) in baseline.items()}
    print("substitution", eps, gap+1, "all 60 extensions OK")
