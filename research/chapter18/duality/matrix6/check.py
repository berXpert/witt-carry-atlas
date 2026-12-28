"""D6 third control. Reconstruction adapted from ../boundary4/check.py."""
import sys
from itertools import combinations
from subprocess import check_output
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

root = Path(__file__).resolve().parents[2]
run_path(str(root / "scale13/verify.py"))["scalar"]()
N = 5022
K = N-1458
if len(sys.argv) == 1:
    read = run_path(str(root / "arcs/check.py"))["ghost_reader"](N-1)
else:
    def read(w):
        output = check_output([sys.argv[1]], input=f"{w} {N-1} 2\n", text=True)
        rows = [list(map(int, row)) for row in output.split()]
        assert len(rows) == 2 and all(len(row) == N for row in rows)
        return rows


def cut(a, n):
    return a[:n]+[0]*(N-n)


def add(*rows):
    return [sum(row) % 3 for row in zip(*rows)]


def neg(a):
    return [(-x) % 3 for x in a]


def polar(a):
    b = a.copy()
    b[::3] = [0]*len(b[::3])
    return b


def mul(a, b):
    N = len(a)
    assert N == len(b)
    # 4*N < 65536 prevents cross-slot carries.
    def pack(row):
        return int.from_bytes(b"".join(x.to_bytes(2, "little") for x in row), "little")
    raw = ((pack(a)*pack(b)) & ((1 << (16*N))-1)).to_bytes(2*N, "little")
    return [(raw[i]+256*raw[i+1]) % 3 for i in range(0, 2*N, 2)]


def power(a, n):
    if n == 1:
        return a
    if n % 3 == 0:
        out = [0]*N
        out[::3] = power(a, n//3)[:N//3]
        return out
    if n % 2:
        return mul(a, power(a, n-1))
    b = power(a, n//2)
    return mul(b, b)


def first(a):
    return next(((i, c) for i, c in enumerate(a) if c), None)


def check(w):
    print(w)
    r, s, u, v = (read(w[:-j])[0] for j in (4, 3, 2, 1))
    p, q = read(w)
    p2, p3, p4 = (power(p, n) for n in (2, 3, 4))
    c11 = add(p3, power(s, 27), power(u, 21), neg(mul(power(v, 6), power(r, 27))))
    base = add(c11, neg(p4), power(p, 5), neg(power(p, 7)))
    aux = power(u, 27)

    def rebuild(b):
        y = add(b, p2)
        z = cut(add(base, neg(mul(p2, power(b, 2))), neg(mul(p4, b))), K)
        y2 = power(y, 2)
        x = cut(add(z, neg(y2)), K)
        y4 = power(y2, 2)
        second = add(power(y, 3), aux, y4, mul(y4, y), mul(y2, power(z, 2)))
        return y, z, x, second, add(second, power(x, 2))

    y, z, x, b, t = rebuild(q)
    aa, bb = read(w+"2")
    assert y == aa and z[:K] == bb[:K]
    aa, bb = read(w+"21")
    assert x[:K] == aa[:K] and b == bb and t == read(w+"212")[0]
    assert not any(add(q, neg(p2))[:1134])
    assert first(p) == (486, 1) and first(q) == (972, 1)
    print("starts", first(polar(y)), first(polar(x)), first(t))
    assert first(polar(y))[0] >= 1216 and first(polar(x))[0] >= 2431
    d = [0]*N
    d[1458] = 1
    _, zo, xo, bo, to = rebuild(add(q, neg(d)))
    assert zo == z and not any(polar(add(b, neg(bo))))
    a = polar(add(x, neg(xo)))
    target = polar(add(t, neg(to)))
    assert a == polar(cut(mul(y, d), K))
    assert target == neg(polar(mul(mul(x, y), d)))
    def strip(row, offset):
        return [row[offset+i:offset+891:3] for i in (1, 2)]
    return strip(a, 2673), strip(target, 4131)


def det(a, b):
    return add(mul(a[0], b[1]), neg(mul(a[1], b[0])))


def scale(v, scalar):
    return [mul(row, scalar) for row in v]


def combine(a, b, s, t):
    return [add(x, y) for x, y in zip(scale(a, s), scale(b, t))]


def inv(a):
    b = [a[0]]
    for i in range(1, len(a)):
        b.append(-a[0]*sum(x*a[i-j] for j, x in enumerate(b)) % 3)
    assert mul(a, b) == [1]+[0]*(len(a)-1)
    return b


def interleave(v):
    return [c for pair in zip(*v) for c in pair]


def degree(i):
    return 4132+3*(i//2)+i%2


def compare(control, third):
    (a, b), (c, d) = control
    v, w = third
    r = inv(det(a, c))
    s, t = mul(det(v, c), r), mul(det(a, v), r)
    assert combine(a, c, s, t) == v
    pred = combine(b, d, s, t)
    error = add(interleave(w), neg(interleave(pred)))
    i = first(error)
    print("leading input", [row[0] for row in v], "coordinates", s[0], t[0])
    print("matrix error", None if not i else (degree(i[0]), i[1]), "first high coordinates",
          first(s[162:]), first(t[162:]))


words = ["0"*z+"2111"+e+"212211" for e in "12" for z in range(3)]
cols = []
for word in words:
    cols.append(check(word))
    if len(cols) >= 3:
        compare(cols[:2], cols[-1])


def pack(v):
    return tuple(sum((x == k) << i for i, x in enumerate(v)) for k in (1, 2))


def plus(a, b):
    # Separate bitsets for trits one and two, with zero implicit.
    x, y = a
    p, q = b
    return ((x & ~(p | q)) | (p & ~(x | y)) | (y & q),
            (y & ~(p | q)) | (q & ~(x | y)) | (x & p))


def lead(row):
    bits = row[0] | row[1]
    return (bits & -bits).bit_length()-1 if bits else 594


def filtered(rows, save=False):
    pivots = {}
    bad = 594
    dependent = 594
    for idx, (a, b) in enumerate(rows):
        v, w = pack(interleave(a)), pack(interleave(b))
        for j in range(162):
            coeff = (1 << (idx*162+j), 0)
            x, y = [tuple((z << (2*j)) & ((1 << 594)-1) for z in r) for r in (v, w)]
            while True:
                k = lead(x)
                if lead(y) < k:
                    bad = min(bad, lead(y))
                if k == 594:
                    if save and lead(y) < dependent:
                        relation = coeff
                    dependent = min(dependent, lead(y))
                    break
                if x[1] >> k & 1:
                    x, y, coeff = x[::-1], y[::-1], coeff[::-1]
                if k not in pivots:
                    pivots[k] = x, y, coeff
                    break
                l, r, old = pivots[k]
                coeff = plus(coeff, old[::-1])
                x, y = plus(x, l[::-1]), plus(y, r[::-1])
    if save:
        # Verify the relation again by ordinary convolution without bitsets.
        sums = [[0]*594, [0]*594]
        for i, pair in enumerate(rows):
            c = [((relation[0] >> j) & 1)+2*((relation[1] >> j) & 1)
                 for j in range(162*i, 162*i+162)]
            print("relation", i, "".join(map(str, c)))
            for r, col in enumerate(pair):
                sums[r] = add(sums[r], interleave(scale(col, c+[0]*135)))
        assert not any(sums[0]) and first(sums[1])[0] == dependent
        print("zero input, first output", degree(dependent), sums[1][dependent])
    return len(pivots), degree(bad) if bad < 594 else None, degree(dependent) if dependent < 594 else None


for size in (3, 4):
    for ids in combinations(range(6), size):
        label = "".join(map(str, ids))
        result = filtered([cols[i] for i in ids], save=label in ("0123", "1245"))
        assert result == ((486, None, None) if size == 3 else
                          (593, 4871, 4871) if label == "1245" else (594, 4868, 4868))
        print("linear", label, result)
print("linear all", filtered(cols))
