"""Recover the Artin exponent within one torsion field, without height data."""

import json
import sys
import subprocess
from pathlib import Path

if not __debug__ or len(sys.argv) != 3 or sys.argv[2] not in ("1", "2", "3", "4"):
    raise SystemExit(
        "usage: python3 pivot.py /path/to/gp 1|2|3|4 (assertions required)"
    )
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "local"))
import local as L

L.configure(int(sys.argv[2]))
from local import N, P, R, add, e, i, leading, mod, n, s, tr


def verify():
    """Check the balanced tau orbit, all scalar norms, and the short addition chains."""
    assert (2 * 11**2 + 1) % mod == 0 and (44**2 + 9 - 1) % mod == 0
    for l, (x, y) in enumerate([(-44, 3), (82, -99), (1, -54), (1, 81)]):
        m = 3**l
        assert R(-44, 3) ** m == R(x, y)
        assert pow(-2, m, mod) == (1 - 3 * m) % mod
    autos = set()
    for j in range(8):
        z = R(-11, -11) ** j
        for _ in range(N):
            x, y = z.coeff(0)
            for k in range(N):
                assert (x * x + y * y - (-1) ** j * pow(4, k, mod)) % mod == 0
                autos.add((x, y))
                x, y = (-2 * x) % mod, (-2 * y) % mod
            z = z * R(-44, 3)
    assert len(autos) == e


def maps():
    t = [s]
    for _ in range(4):
        t.append(tr(t[-1]))
    dr = -add(add(s, s), t[2])
    yield "delta", add(dr, i * dr)
    yield "tau0", add(add(add(add(s, t[2]), t[3]), -t[4]), i * t[1])
    yield "tau1", add(add(s, t[4]), -i * add(t[4], add(t[2], t[2])))
    yield "tau2", add(s, -i * add(t[3], t[3]))
    yield "tau3", add(s, i * t[4])
    yield "gamma0", -add(s, s)
    for l in range(1, 4):
        yield "gamma" + str(l), add(s, -t[l + 1])


def cut(x):
    return R(x.a % f, x.b % f)


def vec(a):
    return [int(x) for x in a.coeffs()]


def inflate(a):
    row = [0] * (4 * len(a))
    row[::4] = vec(a)
    return P(row)


def shrink(a):
    b = P(vec(a)[::4])
    assert inflate(b) == a
    return b


def compose(x, z):
    """Substitute z into a real polynomial in four residue classes."""
    from flint import nmod_mat

    F = shrink(f)
    d = F.degree()
    t = cut(z**4)
    t = R(shrink(t.a), shrink(t.b))
    digits = vec(x)
    if not t.b:

        def evaluate(row):
            return R(P(row).compose_mod(t.a, F))
    else:
        k = int(d**0.5) + 1

        def reduce(y):
            return R(y.a % F, y.b % F)

        def pad(a):
            return vec(a) + [0] * (d - len(a))

        u = R(1)
        powers = []
        for _ in range(k):
            powers.append(pad(u.a) + pad(u.b))
            u = reduce(u * t)
        matrix = nmod_mat(powers, mod)

        def evaluate(row):
            row = row + [0] * (k * k - len(row))
            blocks = nmod_mat([row[j : j + k] for j in range(0, k * k, k)], mod)
            out = R()
            for r in reversed((blocks * matrix).tolist()):
                out = reduce(out * u) + R(P(r[:d]), P(r[d:]))
            return out

    out = R()
    for j in reversed(range(4)):
        value = evaluate(digits[j::4])
        out = cut(out * z) + R(inflate(value.a), inflate(value.b))
    return out


def rotate(x):
    """Substitute -i*s."""
    a, b = vec(x.a), vec(x.b)
    a.extend([0] * (e - len(a)))
    b.extend([0] * (e - len(b)))
    a[1::4], b[1::4] = b[1::4], [-y for y in a[1::4]]
    a[2::4], b[2::4] = [-y for y in a[2::4]], [-y for y in b[2::4]]
    a[3::4], b[3::4] = [-y for y in b[3::4]], a[3::4]
    return R(P(a), P(b))


def norm(x):
    return (x.a * x.a + x.b * x.b) % f


def project(h, images):
    def power(x, k):
        return x.pow_mod(k % N, f)

    def neg(x):
        return rotate(rotate(R(x))).a

    x = norm(compose(h, images["delta"]))
    v = (h * power(neg(h), -1) % f) * (power(x, 11) * power(neg(x), -11) % f) % f
    w = R(-44, 3)
    for l in range(n):
        z = images["tau" + str(l)]
        a, b = w.inv().coeff(0)
        x = compose(v, z)
        v = v * power(norm(x), a) % f * power(norm(rotate(x)), -b) % f
        w = w**3
    a, d = v, P([1])
    for l in range(n):
        m = 3**l

        def shift(x):
            if x == P([1]):
                return x
            y = compose(x, images["gamma" + str(l)])
            assert not y.b
            return power(y.a, pow(-2, -m, N))

        b = shift(a)
        c = shift(b)
        r = shift(d)
        d = d * r % f * shift(r) % f * power(b, -m) % f * power(c, -2 * m) % f
        a = a * b % f * c % f
    return d * d % f


def third(x):
    a = vec(x)
    assert all(y % 3 == 0 for y in a)
    return P([y // 3 for y in a])


def root(w, p):
    """Lift one cube at coefficient precision 3^p. Return the first obstruction."""

    def residual():
        return (w - x.pow_mod(3, f)) % f

    x = P([1])
    r = residual()
    m = 1
    half = e // 2
    top = e + half
    while m < half:
        stop = min(e // 3, (e + m + 2) // 3) if m < e // 3 else (e + m + 2) // 3
        offset = 0 if m < e // 3 else e
        digits = r if offset == 0 else third(r).mul_low(Qinv, e)
        x += P([0] * m + [int(digits[3 * j - offset]) % 3 for j in range(m, stop)])
        r = residual()
        v, a = leading(r)
        if v < 3 * stop:
            assert 3 * m <= v and v % 3
            return None, v, a
        m = stop
    v, a = leading(r)
    if v == top:
        x += P([0] * half + [-a])
        r = residual()
        v, a = leading(r)
    assert v > top
    if p > 2:
        while v < p * e:
            inv = x.inverse_series_trunc(e)
            for _ in range((p - 2).bit_length()):
                inv = inv * (2 - x * inv % f) % f
            x = (x + third(r) * inv.pow_mod(2, f)) % f
            r = residual()
            step, _ = leading(r)
            assert step > v
            v = step
    return x, v, 0


def digit(w, k):
    """The top digit after k-1 successful cube extractions."""
    orig = w
    for p in range(k + 1, 1, -1):
        w, v, a = root(w, p)
        if a:
            assert p == 2 and v == 3 * e // 2 - 1, (p, v, a)
            return a
    assert leading(orig - w.pow_mod(3**k, f))[0] > k * e + e // 2
    return 0


def finish(U, M):
    global Qinv
    Qinv = (-third(f.truncate(e)) * pow(int(f[e]), -1, mod)).inverse_series_trunc(e)
    assert int(U[0]) % 3 == int(M[0]) % 3 == 1
    j = 0
    for k in range(1, n + 1):
        step = 3 ** (k - 1)
        row = U * M.pow_mod(j, f) % f
        pivot = M.pow_mod(step, f)
        a, b = digit(row, k), digit(pivot, k)
        assert b == pow(-1, n, 3)
        d = (-a * b) % 3
        print("power", 3**k, "base", j, "defect", a, "pivot", b, "digit", d)
        j += step * d
    checks = [digit(row * pivot.pow_mod(t, f) % f, n) for t in range(3)]
    assert checks == [(a + b * t) % 3 for t in range(3)] and checks[d] == 0
    print("final candidates", checks, "j", j, "square", pow(j * pow(1360, -1, N), 2, N))


if __name__ == "__main__":
    verify()
    f = L.field()
    print("N", N, "e", e, "precision", L.order, "cutoff", e * n + e // 2)
    F, psi = map(
        json.loads,
        subprocess.check_output(
            [sys.argv[1], "-fq", Path(L.__file__).with_name("torsion.gp")]
        ).splitlines(),
    )
    h = cut(L.series(F, psi))
    point = cut(L.miller())
    assert not h.b and not point.b
    images = {name: cut(z) for name, z in maps()}
    finish(project(h.a, images), point.a)
