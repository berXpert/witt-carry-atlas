"""Direct evaluation of the cubic norm. No height or Artin matching exponents."""

import json
import subprocess
import sys
from pathlib import Path

if not __debug__ or len(sys.argv) != 3 or sys.argv[2] not in ("1", "2", "3"):
    raise SystemExit("usage: python3 norm.py /path/to/gp 1|2|3 (assertions required)")
n = int(sys.argv[2])
base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base / "local"))
import local as L
from local import P, R, cut, add, tr

sys.path.insert(0, str(base / "pivot"))
import pivot

precision = 7
modulus = 3**precision


def coefficients(f):
    return [int(x) for x in f.coeffs()]


def third(f):
    row = coefficients(f)
    assert all(x % 3 == 0 for x in row)
    return P([x // 3 for x in row])


def alpha(f):
    row = coefficients(f)
    row[1::2] = [-x for x in row[1::2]]
    return P(row)


class Field:
    def __init__(self, level):
        # local.py has a single series context. Both fields use the same
        # coefficient modulus, and all two-field operations use self.f.
        L.configure(level)
        pivot.mod, pivot.e, pivot.n, pivot.N = L.mod, L.e, L.n, L.N
        pivot.verify()
        L.mod = modulus
        L.order = L.e * precision
        L.s, L.i = R(P([0, 1])), R(0, 1)
        self.e = L.e
        self.f = L.f = L.field()
        pivot.f, pivot.mod, pivot.s, pivot.i, pivot.e, pivot.n, pivot.N = (
            self.f,
            L.mod,
            L.s,
            L.i,
            L.e,
            L.n,
            L.N,
        )

    def mul(self, *args):
        out = P([1])
        for a in args:
            out = out * a % self.f
        return out

    def inv(self, x):
        assert int(x[0]) % 3
        r = x.inverse_series_trunc(self.e)
        for _ in range((precision - 1).bit_length()):
            r = self.mul(r, 2 - self.mul(x, r))
        assert self.mul(x, r) == P([1])
        return r

    def val(self, x):
        if not x:
            return precision * self.e, 0
        row = coefficients(x)
        for k in range(precision):
            for j, d in enumerate(row):
                if d % 3:
                    return k * self.e + j, d % 3
            row = [x // 3 for x in row]
        raise AssertionError

    def agrees(self, x, y, p):
        assert self.val(x - y)[0] >= p * self.e

    def cube_root(self, c):
        x = P([1])
        last = 0
        while True:
            j, d = self.val(c - self.mul(x, x, x))
            assert j > last
            last = j
            if j >= precision * self.e:
                return x
            if 2 * j <= 3 * self.e:
                assert j % 3 == 0
                k = j // 3
                if 2 * k == self.e:
                    d = -d
            else:
                x += self.mul(third(c - self.mul(x, x, x)), self.inv(self.mul(x, x)))
                continue
            x += P([0] * (k % self.e) + [d * 3 ** (k // self.e)])

    def unit_part(self, x):
        v, d = self.val(x)
        assert v % 3 == 0 and d
        # Remove s^v using s^e=3Q.
        losses = (v + self.e - 1) // self.e
        r = self.mul(x, P([0] * (losses * self.e - v) + [1]))
        q = -third(self.f.truncate(self.e)) * pow(int(self.f[self.e]), -1, modulus)
        for _ in range(losses):
            r = third(r)
        r = self.mul(r, self.inv(q).pow_mod(losses, self.f))
        assert int(r[0]) % 3 == d
        return (r if d == 1 else -r), losses

    def rows(self, x):
        # Strip balanced Witt digits up to the cube cutoff.
        out = {}
        a, b = x, P([1])
        last = 0
        while True:
            j, d = self.val(a - b)
            assert j > last
            if 2 * j >= 3 * self.e:
                return out
            last = j
            if j % 3:
                out[j] = d
                m, k = j, 1
            else:
                m, k = j, 1
                while m % 3 == 0:
                    m, k = m // 3, 3 * k
            f = P([1] + [0] * (m - 1) + [1]).pow_mod(k, self.f)
            if d == 1:
                b = self.mul(b, f)
            else:
                a = self.mul(a, f)


class Extension(Field):
    def __init__(self, level):
        super().__init__(level)
        self.low = cut(-tr(L.s)).a

    def embed(self, x):
        return pivot.compose(x, R(self.low)).a

    def descend(self, x, p):
        r = P([])
        for k in range(p):
            a = coefficients(x)
            assert all(y % 3 == 0 for j, y in enumerate(a) if j % 9)
            step = P([y % 3 for y in a[::9]])
            r += step * 3**k
            x = third(x - self.embed(step))
        return r


def blocks(field, h, count):
    # Select the balanced mod-3 real weights, retaining exact integer
    # exponents under the cyclic and norm-one actions.
    assert all(
        ((R(-11, -11) ** (-j)).coeff(0)[0] - w) % 3 == 0
        for j, w in enumerate([1, -1, 0, -1, -1, 1, 0, 1])
    )

    def norm(x):
        return (x.a * x.a + x.b * x.b) % field.f

    images = {key: cut(z) for key, z in pivot.maps()}
    h = cut(h).a
    x = norm(pivot.compose(h, images["delta"]))
    a = field.mul(h, alpha(x))
    v = field.mul(alpha(a), field.inv(a))
    v = field.mul(v, v)
    for j in range(L.n):
        v = field.mul(v, norm(pivot.compose(v, images["tau" + str(j)])))
    for j in range(n):
        z = images["gamma" + str(j)]
        b = pivot.compose(v, z).a
        v = field.mul(v, b, pivot.compose(b, z).a)
    if count == 1:
        return [v]
    z = images["gamma" + str(n)]
    v1 = pivot.compose(v, z).a
    return [v, v1, pivot.compose(v1, z).a]


def run():
    gp = (base / "local" / "torsion.gp").read_text().replace("243", str(modulus))
    F, psi = map(
        json.loads,
        subprocess.check_output([sys.argv[1], "-fq"], input=gp.encode()).splitlines(),
    )
    K = Field(n)
    (C,) = blocks(K, L.series(F, psi), 1)
    c = K.cube_root(C)
    print(
        "N",
        3**n,
        "lower e",
        K.e,
        "precision",
        precision,
        "C depth",
        K.val(C - 1)[0],
        "c depth",
        K.val(c - 1)[0],
    )
    E = Extension(n + 1)
    assert not E.embed(K.f)
    V = blocks(E, L.series(F, psi), 3)
    assert E.descend(E.mul(*V), precision) == C
    assert all(E.mul(v, alpha(v)) == P([1]) for v in V)
    sigma = cut(add(L.s, -tr_iter(L.s, n + 1))).a
    rotate = lambda x: pivot.compose(x, R(sigma)).a
    assert [rotate(v) for v in V] == V[1:] + V[:1]
    ci = E.embed(K.inv(c))
    b = [E.mul(v, ci) for v in V]
    assert E.mul(*b) == P([1])
    p = precision - 1
    A = [1 + E.inv(b[j]) + b[j - 1] for j in range(3)]
    assert [rotate(a) for a in A] == A[1:] + A[:1]
    assert E.mul(A[0], b[0]) == A[1]
    for a in A:
        E.agrees(E.mul(a, alpha(a)), E.mul(A[0], alpha(A[0])), p)
    X = E.mul(*A)
    D = E.mul(V[0] - V[1], V[0] - V[2], V[1] - V[2], E.inv(E.embed(C)))
    B = 3 + sum(b) + sum(E.inv(x) for x in b)
    E.agrees(X - alpha(X), D, p)
    E.agrees(E.mul(X, alpha(X)), E.mul(B, B, B), p)
    E.agrees(
        X, 6 + 3 * (B - 3) + sum(E.mul(V[j], E.inv(V[j - 1])) for j in range(3)), p
    )
    print(
        "upper e",
        E.e,
        "V0 depth",
        E.val(V[0] - 1)[0],
        "b depth",
        E.val(b[0] - 1)[0],
        "A valuation",
        E.val(A[0])[0],
    )
    norm = E.descend(X, p)
    assert E.val(X)[0] == 9 * K.val(norm)[0] and K.val(norm)[0] < p * K.e
    unit, losses = K.unit_part(norm)
    assert p - losses >= 2
    rows = K.rows(unit)
    print(
        "lower norm valuation",
        K.val(norm)[0],
        "unit precision >=",
        p - losses,
        "rows",
        len(rows),
        "top",
        rows.get(3 * K.e // 2 - 1, 0),
    )
    print(json.dumps(rows, indent=2))


def tr_iter(x, n):
    for _ in range(n):
        x = tr(x)
    return x


if __name__ == "__main__":
    run()
