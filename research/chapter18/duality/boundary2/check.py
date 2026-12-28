"""Compare corrected word jets with one omitted cube and check the polar rows."""
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

arc = run_path(str(Path(__file__).resolve().parents[2] / "arcs/check.py"))
K, T = 2916, 4374
read = arc["ghost_reader"](T-1)


def cut(a, n):
    return a[:n] + [0]*(T-n)


def mul(a, b):
    # Each ordinary convolution coefficient is at most 4*T < 2^16.
    def pack(row):
        return int.from_bytes(b"".join(x.to_bytes(2, "little") for x in row), "little")
    product = pack(a)*pack(b)
    raw = (product & ((1 << (16*T))-1)).to_bytes(2*T, "little")
    return [(raw[i]+256*raw[i+1]) % 3 for i in range(0, 2*T, 2)]


def add(*args):
    return [sum(row) % 3 for row in zip(*args)]


def sub(a, b):
    return [(x-y) % 3 for x, y in zip(a, b)]


def times(a, sign):
    return [sign*x % 3 for x in a]


def pair(p, q, a):
    # Append a then 1.
    p2 = mul(p, p)
    p3 = mul(p2, p)
    p4 = mul(p3, p)
    y = sub(q, times(p2, a))
    y2 = mul(y, y)
    x = sub(add(p3, times(p4, a), mul(p4, p)), y2)
    v = add(mul(y2, y), mul(y2, y2))
    return y, x, v


def first(a, noncube=False):
    return next(((i, c) for i, c in enumerate(a) if c and (not noncube or i % 3)), None)


def check(word):
    a, b = read(word[:-2])
    _, p0, q0 = pair(cut(a, 488), cut(b, 650), 1)
    p, q = read(word)
    assert p[:974] == p0[:974]
    assert sub(q, q0)[:1460] == [0]*1458+[1, 0]
    p, q = cut(p, 1458), cut(q, 1944)
    assert first(p) == (486, 1) and first(q) == (972, 1)
    y, x, v = pair(p, q, 2)
    x = cut(x, K)
    t = add(v, mul(x, x))
    assert read(word+"2")[0][:1944] == y[:1944]
    aa, bb = read(word+"21")
    assert aa[:K] == x[:K] and bb == v
    assert read(word+"212")[0] == t
    assert first(y) == (972, 2) and first(y, True) == (1216, 2)
    assert first(x) == (1458, 1) and first(v) == (2916, 2)
    assert first(t, True) == (3889, 2)
    # Joint comparison. Only p^3 below 1944 can act on a change of order 2430.
    cube = [0]*T
    cube[:1944:3] = p[:648]
    assert x[:1944] == cube[:1944]
    xy = mul(x, y)
    assert first(xy, True) == (2674, 2)

    def omit(d):
        _, xo, vo = pair(p, sub(q, d), 2)
        xo = cut(xo, K)
        to = add(vo, mul(xo, xo))
        dx, dt = sub(x, xo), sub(t, to)
        assert vo == v
        assert dx == cut(mul(y, d), K)
        assert dt == times(mul(xy, d), -1)
        assert dt == times(mul(cube, dx), -1)
        return xo, to, dx, dt

    d = [0]*T
    d[1458] = 1
    xo, to, dx, dt = omit(d)
    assert first(dx) == (2430, 2) and first(dx, True) == (2674, 2)
    assert first(dt) == (3888, 1) and first(dt, True) == (4132, 1)
    assert first(to, True) == (3889, 2)
    print(word, "actual omitted difference")
    for label, new, old, i in (("X", x, xo, 2430), ("X", x, xo, 2674),
                               ("T", t, to, 3888), ("T", t, to, 3889),
                               ("T", t, to, 4132)):
        print(label, i, new[i], old[i], (new[i]-old[i]) % 3)
    # Each cube basis direction, all noncube coefficient readings.
    for j in range(1458, 1944, 3):
        d = [0]*T
        d[j] = 1
        _, _, dx, dt = omit(d)
        for z, multiplier, n, h, c in ((dx, y, K, 1216, 2),
                                       (dt, times(xy, -1), T, 2674, 1)):
            for i in range(n):
                if i % 3:
                    assert z[i] == (multiplier[i-j] if i >= j else 0)
            assert first(z, True) == ((h+j, c) if h+j < n else None)
    print("162 cube columns, 81 visible in each map")


for w in ("21111212211", "021111212211"):
    check(w)
