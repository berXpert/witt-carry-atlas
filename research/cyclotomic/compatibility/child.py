"""Child Robert blocks through modulus 243. No height or parent data."""

import json
import sys
import subprocess
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "local"))
import local as L
from local import R, P, tr

odd = sys.argv[-1:] == ["--odd"]
if odd:
    sys.argv.pop()
full = sys.argv[-1:] == ["--full"]
if full:
    sys.argv.pop()
if not __debug__ or len(sys.argv) != 3 or sys.argv[2] not in ("2", "3", "4", "5"):
    raise SystemExit(
        "usage: python3 child.py /path/to/gp 2|3|4|5 [--full|--odd] (assertions required)"
    )
level = int(sys.argv[2])
N = 3**level
E = 8 * N * N
D = E // 2
limit = E + D
L.mod = 9
L.order = limit
s = L.s = R(P([0, 1]))
i = L.i = R(0, 1)


def vec(a):
    return [int(x) for x in a.coeffs()]


def cut(x):
    def component(a):
        return a.truncate(E) + a.right_shift(E).truncate(D) * 3

    return R(component(x.a), component(x.b))


def bound(parent):
    """Sufficient input depth for the norm class at parent modulus 3^parent."""
    m = 3**parent
    ram = 72 * m * m
    breaks = [9**j - 1 for j in range(1, parent + 2)]
    breaks.extend(12 * m * (3**j - 1) for j in range(1, parent + 1))
    # Divide out the last displacement sigma - 1, then invert the three-term products.
    target = 3 * ram // 2 + 1 - 12 * m * (3 * m - 1)
    for b in reversed(breaks):
        assert 2 * b < ram
        target = max((target + 2) // 3, target - 2 * b)
    assert 0 < target <= ram
    return target


def unit():
    if odd:
        # The h block weights are -r instead of -2r. Invert by reflection.
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "robertnorm"))
        from orbit import odd_series, orbit, data

        p, q = orbit(data(sys.argv[1])[0])
        L.order = bound(level - 1)
        v = odd_series(L, p, q)
        assert not v.b and int(v.a[7]) % 3 == 2
        L.order = limit
        return P([((-1) ** j * x) % 3 for j, x in enumerate(vec(v.a))])
    F, psi = map(
        json.loads,
        subprocess.check_output(
            [sys.argv[1], "-fq", Path(L.__file__).with_name("torsion.gp")]
        ).splitlines(),
    )
    L.order = limit if full else bound(level - 1)
    h = cut(L.series(F, psi))
    assert not h.b
    L.order = limit
    return h.a if full else P([v % 3 for v in vec(h.a)])


def sqrt_unit(v):
    a = P([1])
    size = 1
    while size < limit:
        size = min(2 * size, limit)
        a = (a + v.mul_low(a.inverse_series_trunc(size), size)) * 5
    assert a.mul_low(a, limit) == v
    return a


def W(x):
    assert not x.b
    return R(sqrt_unit((1 + L.A * x**4).a))


def plus(x, y):
    return (x * W(y) + y * W(x)) / (1 - L.A * x**2 * y**2)


def mixed(x, y):
    return (x * W(y) + i * y * W(x)) / (1 + L.A * x**2 * y**2)


def maps():
    t = [s]
    for _ in range(5):
        t.append(cut(tr(t[-1])))
    r = cut(3 + 6 * L.A * t[level] ** 4 - L.A**2 * t[level] ** 8)
    assert not r.b and not r.a.truncate(D) and not 3 * r.a

    def scalar(k):
        terms = []
        for a in t:
            d = (k + 1) % 3 - 1
            if d:
                terms.append(a if d > 0 else -a)
            k = (k - d) // 3
        assert not k
        a = terms.pop()
        for b in terms:
            a = cut(plus(a, b))
        return a

    x = scalar(-254)
    yield "delta", cut(mixed(x, x))
    a, b = -287, 3
    for j in range(level):
        yield "tau" + str(j), cut(mixed(scalar(a), scalar(b)))
        a, b = (
            (a**3 - 3 * a * b * b + 364) % 729 - 364,
            (3 * a * a * b - b**3 + 364) % 729 - 364,
        )
    for j in range(level):
        yield "gamma" + str(j), scalar((pow(-2, 3**j, 729) + 364) % 729 - 364)


def low(x, y, m):
    a, b = x.a, x.b
    c, d = y.a, y.b
    return R(a.mul_low(c, m) - b.mul_low(d, m), a.mul_low(d, m) + b.mul_low(c, m))


def compose(x, z):
    """Evaluate a real polynomial at z, using (z^3)^3 = conjugate(z^3)(s^3) mod 9."""
    from flint import nmod_mat

    g = z**3
    q = 1
    while q * 100 < E:
        q *= 3
    xrow = vec(x) + [0] * (E - len(x))
    assert len(xrow) == E
    size = 3 * limit // q
    width = E // q

    # Evaluate all residue classes of x at g by one matrix multiplication.
    def pad(a):
        return vec(a) + [0] * (size - len(a))

    u = R(1)
    powers = []
    for j in range(width):
        powers.append(pad(u.a) + (pad(u.b) if g.b else []))
        u = low(u, g, size)
    powers = nmod_mat(powers, 9)

    def build(idx, step, m):
        if step == q:
            row = (nmod_mat([xrow[idx::q]], 9) * powers).tolist()[0]
            return R(P(row[:size]), P(row[size:]))

        def child(k):
            v = build(idx + k * step, 3 * step, m // 3)

            def inflate(a):
                a = vec(a)
                b = [0] * (3 * len(a))
                b[::3] = a
                return P(b)

            return R(inflate(v.a), -inflate(v.b))

        return child(0) + low(g, child(1) + low(g, child(2), m), m)

    a, b, c = [build(r, 3, limit) for r in range(3)]
    return cut(a + z * (b + z * c))


def kernel(h, images):
    def neg(x):
        a = vec(x)
        a[1::2] = [-v for v in a[1::2]]
        return P(a)

    def norm(x):
        return cut(R(x.a * x.a + x.b * x.b)).a

    def mul(x, y):
        return cut(R(x * y)).a

    x = norm(compose(h, images["delta"]))
    v = mul(mul(h, mul(neg(h), neg(h))), mul(mul(x, x), neg(x)))

    for j in range(level):
        v = mul(v, norm(compose(v, images["tau" + str(j)])))

    for j in range(level):
        z = images["gamma" + str(j)]
        first = compose(v, z).a
        second = compose(first, z).a
        if j + 1 < level:
            v = mul(mul(v, first), second)

    return mul(second, mul(first, first))


def high(w):
    # Lift the unique truncated Frobenius preimage mod 3.
    digits = [a % 3 for a in vec(w)]
    assert digits[0] == 1 and not any(digits[1::3]) and not any(digits[2::3])
    a = P(digits[::3])
    cube = cut(R(a) ** 3).a
    diff = vec((w - cube).truncate(D))
    assert all(x % 3 == 0 for x in diff)
    g = P([x // 3 for x in diff]).mul_low(cube.inverse_series_trunc(D), D)
    depths = [D - 3**j for j in range(2 * level + 2)]
    inputs = [int(g[m]) % 3 for m in depths]
    top = sum((-1) ** j * x for j, x in enumerate(inputs)) % 3
    print("child", N, "E", E, "cutoff", limit, "ancestors", inputs, "norm top", top)
    values = vec(g) + [0] * (D - len(g))
    for j in range(0, D, 3):
        values[E // 3 + j // 3] -= values[j]
        values[j] = 0
    assert values[-1] % 3 == top
    return [v % 3 for v in values]


def descend(a):
    rows = {}
    e = E // 9
    # By the depth theorem, the pivot at every active row m is E/3+m.
    lower = 3 * (N // 3) ** 2 + 7 * (N // 3) + 1
    assert not any(a[: E // 3 + lower])
    for m in range(lower, 3 * e // 2, 2):
        if not m % 3:
            continue
        v = a[E // 3 + m]
        if not v:
            continue
        rows[m] = v
        if 2 * m < 3 * e // 2:
            rows[2 * m] = 3 - v
        # 4m always exceeds the lower cube cutoff. For odd projection
        # only the first geometric denominator term survives.
        for j, c in (
            (3 * m, -1),
            (9 * m - 8, -m),
            (9 * m - 4, -2 * L.A * m),
            (9 * m, (L.A**2 - 1) // 3 * m),
            (9 * m + 4, 2 * L.A * m),
            (9 * m + 8, L.A**2 * m),
        ):
            if j >= D:
                continue
            while j % 3 == 0:
                j = E // 3 + j // 3
                c = -c
            a[j] = (a[j] - v * c) % 3
        assert a[E // 3 + m] == 0
    assert not any(a)
    assert min(rows) == lower
    return dict(sorted(rows.items()))


def verify():
    # The scalar exponents are needed modulo 3, the substitutions modulo 3N.
    assert (2 * 254**2 + 1) % (3 * N) == 0 and (287**2 + 9 - 1) % (3 * N) == 0
    a, b = -287, 3
    for l in range(level):
        assert (
            (a - 1) % 3 ** (l + 1) == 0
            and b % 3 ** (l + 1) == 0
            and b % 3 ** (l + 2) != 0
        )
        assert (pow(-2, 3**l, 3 * N) - 1) % 3 ** (l + 2) != 0
        a, b = (a**3 - 3 * a * b * b) % (3 * N), (3 * a * a * b - b**3) % (3 * N)
    assert (a, b) == (1, 0)
    # Validate the fast composition against literal substitution in a small field.
    if level == 2:
        for key, z in maps():
            test = P([1, 2, 3, 4, 5, 6, 7, 8, 2, 3, 4, 2, 0, 5, 6, 7])
            assert compose(test, z) == cut(R(test).at(z)), key


if __name__ == "__main__":
    verify()
    h = unit()
    images = dict(maps())
    rows = descend(high(kernel(h, images)))
    print("nonzero", len(rows), "first", min(rows), "last", max(rows))
    print(json.dumps(rows))
