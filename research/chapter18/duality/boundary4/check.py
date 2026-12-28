"""D4 wider word windows and simultaneous cube multiplier equations."""
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

root = Path(__file__).resolve().parents[2]
run_path(str(root / "scale13/verify.py"))["scalar"]()
N = 5022
K = N-1458
read = run_path(str(root / "arcs/check.py"))["ghost_reader"](N-1)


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


def cube_part(a):
    b = [0]*N
    b[::3] = a[::3]
    return b


def mul(a, b):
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


def shift(a, j):
    return [0]*j+a[:N-j]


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
    assert first(polar(x)) == (2431, 1) and first(polar(y)) == (1216, 2)
    xy = mul(x, y)
    print("X2432 Y1217", x[2432], y[1217])

    def omit(d):
        _, zo, xo, bo, to = rebuild(add(q, neg(d)))
        dx, db, dt = (add(a, neg(o)) for a, o in ((x, xo), (b, bo), (t, to)))
        assert z == zo and dx == cut(add(mul(y, d), power(d, 2)), K)
        assert db == add(power(d, 3), mul(power(y, 3), d))
        assert polar(dt) == neg(polar(mul(xy, d)))
        return polar(dx), polar(dt), first(db)

    for j in [1458, 1461, 1701, 1941]:
        d = [0]*N
        d[j] = 1
        dx, dt, hit = omit(d)
        print("D", j, "first V change", hit)
    omit([i//3 % 3 if 1458 <= i < 1944 and i % 3 == 0 else 0 for i in range(N)])

    a = polar(shift(y, 1458))
    target = neg(polar(shift(xy, 1458)))
    assert first(a) == (2674, 2) and first(target) == (4132, 1)
    candidate = neg(cube_part(x))
    defect = add(target, neg(mul(a, candidate)))
    assert first(defect) == (4861, 1)
    print("defect 4861..4868", defect[4861:4869])
    print("Y 1216..1223", y[1216:1224])
    repair = candidate.copy()
    repair[2187] = (repair[2187]+2) % 3
    error = add(target, neg(mul(a, repair)))
    assert first(error) == (4868, 2 if w.startswith("0") else 1)
    # Solve the residue-one lane even after a possible residue-two failure.
    m = [0]*N
    residual = target.copy()
    for i in range(2674, N, 3):
        j = i-2674
        m[j] = 2*residual[i] % 3
        if m[j]:
            for k in range(i, N):
                residual[k] = (residual[k]-m[j]*a[k-j]) % 3
    assert residual == add(target, neg(mul(a, m)))
    assert m[:4869-2674] == repair[:4869-2674]
    assert first(residual) == first(error)
    print("first obstruction", first(residual))
    assert not any(m[:1458])
    for n in range(4374, N+1):
        assert bool(any(error[:n])) == bool(any(residual[:n])) == (n > 4868)
    assert first(polar(shift(y, 1458))) == (2674, 2)
    for j in range(1458, 1944, 3):
        col = polar(cut(shift(y, j), K))
        out = neg(polar(shift(xy, j)))
        assert first(col) == (1216+j, 2) and first(out) == (2674+j, 1)
        assert add(out, neg(mul(repair, col))) == shift(error, j-1458)
    return repair


left, right = map(check, ("21111212211", "021111212211"))
print("repair difference", first(cut(add(left, neg(right)), 4868-2674)))
assert first(cut(add(left, neg(right)), 4868-2674)) == (2193, 1)
