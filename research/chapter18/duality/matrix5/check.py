"""D5 filtered matrix, coefficient transpose and coordinate changes."""
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

L = 297
H = 3*L
Z = [0]*L
one = [1]+[0]*(L-1)
read = run_path(str(Path(__file__).resolve().parents[2] / "arcs/check.py"))["ghost_reader"](3563)


def mul(a, b):
    n = len(a)
    assert n == len(b) and n*4 < 65536
    def pack(p):
        return int.from_bytes(b"".join(x.to_bytes(2, "little") for x in p), "little")
    raw = ((pack(a)*pack(b)) & ((1 << (16*n))-1)).to_bytes(2*n, "little")
    return [(raw[i]+256*raw[i+1]) % 3 for i in range(0, 2*n, 2)]


def add(a, b):
    return [(x+y) % 3 for x, y in zip(a, b)]


def neg(a):
    return [(-x) % 3 for x in a]


def inv(a):
    assert a[0]
    b = [a[0]]
    for i in range(1, L):
        b.append(-a[0]*sum(x*a[i-j] for j, x in enumerate(b)) % 3)
    assert mul(a, b) == one
    return b


def transpose(m):
    return [list(row) for row in zip(*m)]


def apply(m, v):
    return [add(mul(a, v[0]), mul(b, v[1])) for a, b in m]


def adjoint(m, v):
    # Reverse padded rows at equal length, then discard the padding.
    return [row[::-1] for row in apply(transpose(m), [p[::-1] for p in v])]


def product(a, b):
    return transpose([apply(a, col) for col in transpose(b)])


def inverse(m):
    (a, b), (c, d) = m
    r = inv(add(mul(a, d), neg(mul(b, c))))
    out = [[mul(r, d), mul(r, neg(b))], [mul(r, neg(c)), mul(r, a)]]
    assert product(m, out) == [[one, Z], [Z, one]]
    return out


def split(p):
    return [p[1::3], p[2::3]]


def word(w):
    y, _ = read(w+"2")
    x, _ = read(w+"21")
    xy = mul(x, y)
    # Remove t^2673 and t^4131 after using the first correction t^1458.
    a = split(y[1215:1215+H])
    b = split(neg(xy[2673:2673+H]))
    scalar = neg(x[1458:1458+H:3])
    scalar[243] = (scalar[243]+2) % 3
    return a, b, scalar


def shift(p, j):
    return [0]*j+p[:len(p)-j]


def at(m, i):
    return [[p[i] for p in row] for row in m]


def dot(v, w):
    return sum(x*y for p, q in zip(v, w) for x, y in zip(p, q)) % 3


def sparse_product(p, sparse):
    out = [0]*len(p)
    for j, c in sparse:
        for i in range(len(p)-j):
            out[i+j] += c*p[i]
    return [x % 3 for x in out]


def power(p, n):
    out = [1]+[0]*(len(p)-1)
    while n:
        if n % 2:
            out = mul(out, p)
        n //= 2
        p = mul(p, p)
    return out


def transport(m, a, b, eps, gap):
    # f = eps*t+t^(gap+1). Direct substitution on each absolute monomial.
    unit = [eps]+[0]*(H-1)
    unit[gap] = 1
    f = shift(unit, 1)
    g = transpose([split(f), split(mul(f, f))])
    def columns(origin):
        v = power(unit, origin)
        out = [[], []]
        for i in range(1, H):
            v = sparse_product(v, [(0, eps), (gap, 1)])
            if i % 3:
                out[i % 3-1].append(split(shift(v, i)))
        return out

    source = columns(2673)
    target = columns(4131)
    def pull(cols, v):
        return [[dot(c, v) for c in row] for row in cols]

    def push(cols, v):
        out = [[0]*L, [0]*L]
        for row, p in zip(cols, v):
            for c, x in zip(row, p):
                if x:
                    for r in (0, 1):
                        out[r] = [(y+x*z) % 3 for y, z in zip(out[r], c[r])]
        return out

    aa = transpose([push(source, c) for c in transpose(a)])
    bb = transpose([push(target, c) for c in transpose(b)])
    observed = product(bb, inverse(aa))
    def sigma(p):
        q = Z.copy()
        for x in reversed(p):
            q = sparse_product(q, [(1, eps), (gap+1, 1)])
            q[0] = x
        return q

    factor = power(unit[:L], 486)
    conjugate = product(product(g, [[sigma(p) for p in row] for row in m]), inverse(g))
    assert observed == [[mul(factor, p) for p in row] for row in conjugate]
    assert observed[0][1][0] == 0 and observed != m
    # L_source^* M_f^* = M^* L_target^* for a dense reading and endpoint rows.
    for v in (probe, [one, Z], [Z, one[::-1]]):
        assert pull(source, adjoint(observed, v)) == adjoint(m, pull(target, v))
    first = next(i for i in range(L) if at(m, i) != at(observed, i))
    if eps == 2:
        assert first == 243 and at(m, first)[0] != at(observed, first)[0]
    elif gap == 1:
        assert first == 245 and at(m, first)[0] == at(observed, first)[0]
    else:
        assert first == 246
    print("parameter", eps, gap+1, "first change", first)


probe = [[(i*i+2*i+1) % 3 for i in range(L)], [i % 3 for i in range(L)]]
inputs, outputs, scalars = zip(*(word(w) for w in ("21111212211", "021111212211")))
A, B = transpose(inputs), transpose(outputs)
assert at(A, 0) == [[2, 2], [1, 2]] and at(B, 0) == [[1, 1], [2, 1]]
M = product(B, inverse(A))
assert at(M, 0) == [[2, 0], [0, 2]] and product(M, A) == B
inverse(M)
s = scalars[1]
support = [(i, c) for i, c in enumerate(s[:245]) if c]
assert support == [(0, 2), (216, 2), (240, 2), (243, 2), (244, 1)]
print("prefixed scalar before 245", support)
def diff(i):
    return [[(p[i]-s[i]*(r == j)) % 3 for j, p in enumerate(row)] for r, row in enumerate(M)]
assert all(diff(i) == [[0, 0], [0, 0]] for i in range(245))
assert diff(245) == [[2, 1], [1, 0]]
print("constant", at(M, 0), "first difference 245", diff(245))
for a, b in zip(inputs, outputs):
    for j in range(162):
        assert apply(M, [shift(p, j) for p in a]) == [shift(p, j) for p in b]
    # Alternative assignment on one word, with a free second column.
    free = [shift(probe[0], 1), probe[1]]
    alt = [[mul(inv(a[0]), add(y, neg(mul(h, a[1])))), h] for y, h in zip(b, free)]
    assert alt != M and apply(alt, a) == b

for n in range(4374, 5023):
    lengths = [(n-4132+2)//3, (n-4133+2)//3]
    assert lengths[0]-lengths[1] in (0, 1)
    def truncate(v):
        return [p[:l]+[0]*(L-l) for p, l in zip(v, lengths)]
    for a, b in zip(inputs, outputs):
        assert truncate(apply(M, truncate(a))) == truncate(b)
    reading = truncate(probe)
    adj = adjoint(M, reading)
    assert truncate(adj) == adj
    assert dot(apply(M, probe), reading) == dot(probe, adj)
print("324 shifted columns, 649 cuts, transpose OK")
for sign in (1, 2):
    for gap in (1, 3):
        transport(M, A, B, sign, gap)
