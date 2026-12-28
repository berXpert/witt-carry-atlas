"""D3 response reconstruction, polar columns and joint cutoffs, standard Python."""
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

K, N = 3240, 4698
read = run_path(str(Path(__file__).resolve().parents[2] / "arcs/check.py"))["ghost_reader"](N-1)
indices = range(1458, 1944, 3)


def cut(a, n):
    return a[:n] + [0]*(N-n)


def add(*args):
    return [sum(row) % 3 for row in zip(*args)]


def sub(a, b):
    return [(x-y) % 3 for x, y in zip(a, b)]


def mul(a, b):
    # Ordinary convolution coefficients are bounded by 4*N < 65536.
    def pack(row):
        return int.from_bytes(b"".join(x.to_bytes(2, "little") for x in row), "little")
    product = pack(a)*pack(b)
    raw = (product & ((1 << (16*N))-1)).to_bytes(2*N, "little")
    return [(raw[i]+256*raw[i+1]) % 3 for i in range(0, 2*N, 2)]


def frob(a, power=3):
    out = [0]*N
    out[::power] = a[:len(out[::power])]
    return out


def first(a, polar=False):
    return next(((i, c) for i, c in enumerate(a) if c and (not polar or i % 3)), None)


def polar(a):
    b = a.copy()
    b[::3] = [0]*len(b[::3])
    return b


def check(word):
    p, q = read(word)
    p, q = cut(p, 1782), cut(q, 2268)
    h = frob(cut(read(word[:-3])[0], 120), 27)
    j = frob(cut(read(word[:-2])[0], 174), 27)
    p2, p3 = mul(p, p), frob(p)
    p4 = mul(p3, p)
    base = sub(add(p3, h, mul(p4, p)), p4)

    def reconstruct(b):
        y = add(b, p2)
        mixed = add(mul(p2, mul(b, b)), mul(p4, b))
        x = cut(sub(base, add(mixed, mul(y, y))), K)
        v = add(frob(y), j, mul(frob(y), y))
        return y, x, v, add(v, mul(x, x))

    y, x, v, t = reconstruct(q)
    assert y[:2268] == read(word+"2")[0][:2268]
    a, b = read(word+"21")
    assert x[:K] == a[:K] and v == b and t == read(word+"212")[0]
    assert first(y) == (972, 2) and first(y, True) == (1216, 2)
    assert not any(y[973:1134])
    assert first(x, True) == (2431, 1) and first(h) == (2916, 2)
    assert first(sub(x, p3)) == (1944, 1)
    assert first(j) == (4374, 1)
    print(word, "H J", first(h), first(j), "first noncube X", first(x, True))
    print("actual X2916 V4374 T4374 T4375 T4618", x[2916], v[4374], t[4374], t[4375], t[4618])
    xy = mul(x, y)
    x_leads, t_leads = [], []

    def omit(d):
        _, xo, vo, to = reconstruct(sub(q, d))
        dx, dv, dt = sub(x, xo), sub(v, vo), sub(t, to)
        assert dx == cut(add(mul(y, d), mul(d, d)), K)
        assert dv == add(frob(d), mul(frob(y), d))
        assert not any(polar(dv))
        assert dt == sub(dv, mul(x, dx))
        assert polar(dx) == polar(cut(mul(y, d), K))
        assert not any(polar(add(dt, mul(xy, d))))
        return dx, dv, dt

    for i in indices:
        d = [0]*N
        d[i] = 1
        dx, dv, dt = omit(d)
        assert first(dx, True) == (i+1216, 2)
        assert first(dt, True) == (i+2674, 1)
        x_leads.append(first(dx, True)[0])
        t_leads.append(first(dt, True)[0])
        if i in (1458, 1461):
            defect = add(dt, mul(p3, dx))
            print(i, "delta V", first(dv), "defect", first(defect), first(defect, True))
            if i == 1458:
                assert not any(dv)
                assert first(defect) == (4374, 1) and first(defect, True) == (4618, 1)
            else:
                assert first(dv) == (4377, 2)
    omit([(i//3) % 3 if i in indices else 0 for i in range(N)])
    # Distinct pivots in each output. Surviving columns form nested prefixes.
    for n in range(4374, N+1):
        fixed = sum(i < 2916 for i in x_leads)
        sync = sum(i < n-1458 for i in x_leads)
        total = sum(i < n for i in t_leads)
        assert fixed == 81 and sync == total == min(162, (n-4132+2)//3)
        if n in (4374, 4375, 4376, 4615, 4616, 4698):
            print(n, "fixed X, synced X, joint", fixed, sync, total)


for w in ("21111212211", "021111212211"):
    check(w)
