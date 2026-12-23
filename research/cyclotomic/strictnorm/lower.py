"""Predict all nonzero lower-field Witt rows of the Hilbert norm modulo cubes."""

import sys
import subprocess
from pathlib import Path
import json

from rational import predict

if not __debug__ or len(sys.argv) not in (3, 4) or sys.argv[2] not in ("1", "2", "3"):
    raise SystemExit("usage: python3 lower.py /path/to/gp 1|2|3 [output.json]")

base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base / "local"))
import local as L

n = int(sys.argv[2])
N = 3**n
L.configure(n)
# Keep the same lower field but compute one extra coefficient digit.
L.mod = 9 * N
L.order = (n + 2) * L.e
L.s = L.R(L.P([0, 1]))
L.i = L.R(0, 1)
from local import R, P, e, cut, act, add, tr, s, i, W, A

L.f = L.field()
f = L.f


def lower_unit(h):
    """CM projection at level n with centered weights taken modulo 3N."""
    delta = -add(add(s, s), tr(tr(s)))
    delta = cut(add(delta, i * delta))
    tau = cut(add(add(add(s, tr(tr(s))), tr(tr(tr(s)))), i * tr(s)))
    g = cut(-add(s, s))
    assert 2 * 11**2 % (3 * N) == 3 * N - 1 and (37**2 + 9) % (3 * N) == 1

    def norm(x):
        return (x.a * x.a + x.b * x.b) % f

    def power(x, a):
        return x.pow_mod(a % (3 * N), f)

    def neg(x):
        return P([(-1) ** j * int(c) for j, c in enumerate(x.coeffs())])

    x = norm(act(delta, h))
    v = h.a * power(neg(h.a), -1) % f * power(x, 11) % f * power(neg(x), -11) % f
    w = R(37, 3)
    for k in range(n):
        r, b = w.inv().coeff(0)
        u = act(tau, R(v))
        shifted = act(-i * s, u)
        v = v * power(norm(u), r) % f * power(norm(shifted), -b) % f
        if k < n - 1:
            tau = act(tau, act(tau, tau))
            w = w**3
    out = P([1])
    for j in range(N):
        out = out * power(v, -2 * j * pow(-2, -j, 3 * N)) % f
        v = v.compose_mod(g.a, f)
    return out


def child_miller():
    """Tripling at -X followed by the lower Miller function for -[3]X."""
    z = -s
    b = 2 * W(z) / (1 - A * z**4)
    u = b * z

    def stage(x, y):
        line = 1 - A * z**4 - (3 * z**2 + A * z**6) * x - 2 * z**3 * W(z) * y
        secant = (
            b * (1 - b * b) * z**3 * y
            + (W(u) - b**3 * W(z)) * z**2 * x
            - W(u)
            + b * W(z)
        )
        return line * secant / (1 - u**2 * x)

    F = stage(578, 13872) / stage(0, 0)
    m = L.miller()
    return cut(F**N / m).a


def norm_rows(value):
    """Factor U (M')^b through depth (n+3/2)e, discarding cubes after division by N."""
    left, right = value, P([1])
    previous = 0
    rows = {}
    while True:
        j, r = L.leading(left - right)
        if j > n * e + 3 * e // 2:
            return rows
        assert j > previous
        previous = j
        m = j
        k = 0
        while m >= 3 * e // 2 or m % 3 == 0:
            m = m - e if m >= 3 * e // 2 else m // 3
            k += 1
            if 2 * m == e:
                r = 3 - r
        assert k >= n, (j, m, k)
        unit = P([1] + [0] * (m - 1) + [1]).pow_mod(3**k, f)
        if r == 1:
            right = right * unit % f
        else:
            left = left * unit % f
        if k == n:
            assert m not in rows
            rows[m] = r


F, psi = map(
    json.loads,
    subprocess.check_output(
        [sys.argv[1], "-fq", base / "local" / "torsion.gp"]
    ).splitlines(),
)
h = cut(L.series(F, psi))
U = lower_unit(h)
point = child_miller()
b = predict(n + 1)
L.n = n + 1  # leading() now tests n+2 digits.
rows = norm_rows(U * point.pow_mod(b, f) % f)
print(
    "parent",
    N,
    "e",
    e,
    "working depth",
    L.order,
    "cutoff",
    n * e + 3 * e // 2,
    "b_child",
    b,
)
print(
    "nonzero norm rows",
    len(rows),
    "first",
    min(rows),
    "last",
    max(rows),
    "top",
    rows.get(3 * e // 2 - 1, 0),
)
text = json.dumps(rows) + "\n"
if len(sys.argv) == 4:
    Path(sys.argv[3]).write_text(text)
else:
    assert text == Path(__file__).with_name("norm" + str(n) + ".json").read_text()
