"""Direct local Artin square on E34 by projection and a power test.
Usage: python3 local.py /path/to/gp 1|2|3. No interpolation data or height inputs.
"""

import json
import subprocess
import sys
from pathlib import Path

from flint import nmod_poly


def P(a):
    return nmod_poly(a, mod)


A = -1156


class R:
    """Truncated series over (Z/mod)[i] with i^2=-1."""

    def __init__(self, a=0, b=0):
        if isinstance(a, R):
            self.a, self.b = a.a, a.b
        else:
            self.a = a if isinstance(a, nmod_poly) else P([a])
            self.b = b if isinstance(b, nmod_poly) else P([b])

    def __neg__(self):
        return R(-self.a, -self.b)

    def __add__(self, y):
        y = R(y)
        return R(self.a + y.a, self.b + y.b)

    __radd__ = __add__

    def __sub__(self, y):
        return self + -R(y)

    def __rsub__(self, y):
        return -self + y

    def __mul__(self, y):
        c, d = self.a, self.b
        y = R(y)
        a, b = y.a, y.b
        return R(
            c.mul_low(a, order) - d.mul_low(b, order),
            c.mul_low(b, order) + d.mul_low(a, order),
        )

    __rmul__ = __mul__

    def inv(self):
        h = (self.a * self.a + self.b * self.b).inverse_series_trunc(order)
        return R(self.a.mul_low(h, order), -self.b.mul_low(h, order))

    def __truediv__(self, y):
        return self * R(y).inv()

    def __pow__(self, n):
        if n < 0:
            return self.inv() ** (-n)
        if n == 0:
            return R(1)
        if n == 1:
            return self
        a = self ** (n // 2)
        return a * a * (self if n % 2 else 1)

    def __eq__(self, y):
        y = R(y)
        return self.a == y.a and self.b == y.b

    def coeff(self, j):
        return int(self.a[j]), int(self.b[j])

    def at(self, z):
        out = R()
        for j in reversed(range(max(len(self.a), len(self.b)))):
            out = out * z + R(*self.coeff(j))
        return out


def configure(level):
    """Initialize a single field for the command-line replays."""
    global n, N, e, mod, order, s, i
    assert 1 <= level <= 4
    n = level
    N = 3**n
    e = 8 * N * N
    mod = 3 * N
    order = e * (n + 1)
    s = R(P([0, 1]))
    i = R(0, 1)


def W(z):
    v = 1 + A * z**4
    a = R(1)
    for _ in range((order - 1).bit_length() - 2):
        a = (a + v / a) * ((mod + 1) // 2)
    assert a * a == v
    return a


def add(u, v):
    return (u * W(v) + v * W(u)) / (1 - A * u**2 * v**2)


def tr(z):
    return z * (3 + 6 * A * z**4 - A**2 * z**8) / (1 - 6 * A * z**4 - 3 * A**2 * z**8)


def series(F, psi):
    sqrt2 = next(j for j in range(mod) if (j * j + 2) % mod == 0)
    sqrt17 = next(j for j in range(mod) if (j * j + 17) % mod == 0)
    out = R(1)
    t = add(add(s, s), tr(s))
    for sign in (1, -1):
        poly = R(P([a for a, b in F]), P([sign * sqrt17 * b for a, b in F]))
        for delta in (1, -1):
            x = 34 * (1 + sqrt2 * delta * i)
            y = 2 * sign * sqrt17 * i * x
            assert y**2 == x**3 + A * x

            def shift(z, x=x, y=y):
                return ((1 + x * z**2) * (x + A * z**2) + 2 * z * y * W(z)) / (
                    1 - x * z**2
                ) ** 2

            X, Y = shift(s), shift(t)
            v = R(P(psi)).at(X) ** 128 * poly.at(Y) / poly.at(X) ** 25
            out = out * v
    assert not out.b
    h = R(*out.coeff(0)) / out
    if int(h.a[7]) % 3 == 1:
        h = R(P([int(c) * (-1) ** j for j, c in enumerate(h.a.coeffs())]))
    assert int(h.a[7]) % 3 == 2
    return h


def proj(h):
    """Group products for the two CM coordinates, followed by the cyclic derivative."""
    g = -add(s, s)
    tau = add(add(add(s, tr(tr(s))), tr(tr(tr(s)))), i * tr(s))
    dr = -add(add(s, s), tr(tr(s)))
    delta = add(dr, i * dr)

    # delta = -11(1+i), tau =37+3i, g=-2
    def project(x, y, z, w, count):
        a = b = R(1)
        for j in range(count):
            r, t = (R(*w) ** (-j)).coeff(0)
            a *= x ** (r % N) * y ** ((-t) % N)
            b *= x ** (t % N) * y ** (r % N)
            if j + 1 < count:
                x, y = act(z, x), act(z, y)
        return a, b

    def times(x, y):
        a, b = x
        c, d = y
        return cut(a * c), cut(b * d)

    def action(v, z, w):
        x, y = v
        r, t = w.inv().coeff(0)
        x, y = act(z, x), act(z, y)
        return cut(x ** (r % N) * y ** ((-t) % N)), cut(x ** (t % N) * y ** (r % N))

    # Verify the parametrization of all scalar automorphisms.
    assert (2 * 11**2 + 1) % mod == 0 and (37**2 + 9 - 1) % mod == 0
    autos = set()
    for j in range(8):
        for t in range(N):
            z = (R(-11, -11) ** j) * (R(37, 3) ** t)
            for k in range(N):
                a, b = (z * pow(-2, k, mod)).coeff(0)
                assert (a * a + b * b - (-1) ** j * pow(4, k, mod)) % mod == 0
                autos.add((a, b))
    assert len(autos) == e
    v, w = project(h, R(1), delta, (-11, -11), 8)
    z, w0 = cut(tau), R(37, 3)
    # Factor the norm for tau into n three-term sums on the two coordinates.
    for level in range(n):
        first = action((v, w), z, w0)
        second = action(first, z, w0)
        v, w = times(times((v, w), first), second)
        if level + 1 < n:
            z, w0 = act(z, act(z, z)), w0**3

    out = R(1)
    g = cut(g)
    for j in range(N):
        out = cut(out * v ** ((-j * pow(-2, -j, N)) % N))
        if j + 1 < N:
            v = act(g, v)
    return out


def cut(x):
    return R(x.a % f, x.b % f)


def act(z, x):
    """Compose x with z in the field. Use blocks of size ceil(sqrt(e))."""
    from flint import nmod_mat

    z, x = cut(z), cut(x)
    if x == 1:
        return x
    if not z.b:
        return R(x.a.compose_mod(z.a, f), x.b.compose_mod(z.a, f))
    k = int(e**0.5) + 1

    def vec(a, l):
        return [int(x) for x in a.coeffs()] + [0] * (l - len(a))

    u = R(1)
    rows = []
    for j in range(k):
        rows.extend([vec(u.a, e) + vec(u.b, e), vec(-u.b, e) + vec(u.a, e)])
        u = cut(u * z)

    def group(a):
        a = vec(a, k * k)
        return [a[j * k : (j + 1) * k] for j in range(k)]

    rows2 = [a + b for a, b in zip(group(x.a), group(x.b))]
    mat = nmod_mat(rows2, mod) * nmod_mat(rows[::2] + rows[1::2], mod)
    out = R()
    for row in reversed(mat.tolist()):
        out = cut(out * u) + R(P(row[:e]), P(row[e:]))
    return out


def miller():
    """Tate function of [3]T on the divisor (P+R)-(R), R=(0,0)."""

    def value(x, y):
        z = tr(s)
        out = R(1)
        for level in range(n):
            line = 1 - A * z**4 - (3 * z**2 + A * z**6) * x - 2 * z**3 * W(z) * y
            if level == n - 1:
                return out**3 * line
            b = 2 * W(z) / (1 - A * z**4)
            u = b * z
            second = (
                b * (1 - b * b) * z**3 * y
                + (W(u) - b**3 * W(z)) * z**2 * x
                - W(u)
                + b * W(z)
            )
            f3 = line * second / ((1 - u * u * x) * (1 - tr(z) ** 2 * x))
            out = out**3 * f3
            z = tr(z)

    assert 13872**2 == 578**3 + A * 578
    return value(578, 13872) / value(0, 0)


def field():
    a, b = s, R(1)
    for _ in range(n):
        a, b = (
            a * (3 * b**8 + 6 * A * a**4 * b**4 - A**2 * a**8),
            b * (b**8 - 6 * A * a**4 * b**4 - 3 * A**2 * a**8),
        )
    f = (3 * b**8 + 6 * A * a**4 * b**4 - A**2 * a**8).a
    assert f.degree() == e and all(int(f[j]) % 3 == 0 for j in range(e))
    assert int(f[0]) % 9 == 3 and int(f[e]) % 3 == 2
    return f


def leading(z):
    a = z.coeffs()
    a = [int(x) for x in a]
    for r in range(n + 1):
        for j, d in enumerate(a):
            if d % 3:
                return j + r * e, d % 3
        a = [d // 3 for d in a]
    return order, 0


def test(z, f):
    """Reduce by Nth powers up to the exact logarithm cutoff."""
    assert not z.b % f
    z = z.a % f
    assert int(z[0]) % 3 == 1
    j, a = leading(z - 1)
    for m in range(1, e // 2 + 1):
        if j >= order:
            break
        target = m
        sign = 1
        for l in range(n):
            if 2 * target == e:
                sign = -sign
            target = min(3 * target, e + target)
        if target < j:
            continue
        if target > j:
            break
        z = z * P([1] + [0] * (m - 1) + [-sign * a]).pow_mod(N, f) % f
        j, a = leading(z - 1)
    return j


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 3 or sys.argv[2] not in ("1", "2", "3"):
        raise SystemExit(
            "usage: python3 local.py /path/to/gp 1|2|3 (assertions required)"
        )
    configure(int(sys.argv[2]))
    F, psi = map(
        json.loads,
        subprocess.check_output(
            [sys.argv[1], "-fq", Path(__file__).with_name("torsion.gp")]
        ).splitlines(),
    )
    h = series(F, psi)
    print("N", N, "ramification", e, "working modulus", mod, "series cutoff", order)
    if n == 1:
        print("Lambda coefficients", [int(h.a[j]) % 3 for j in range(108)])
    f = field()
    assert add(s, add(s, s)) == tr(s)
    u = proj(h)
    # Include the automorphism fixing s and conjugating i.
    norm = u * R(u.a, -u.b)
    m = miller()
    limit = e * n + e // 2
    levels = [test(norm * m**j, f) for j in range(N)]
    print("cutoff", limit, "depths in exponent order", levels)
    match = [j for j, d in enumerate(levels) if d > limit]
    assert len(match) == 1
    j = match[0]
    print("unique exponent", j, "normalized square", pow(j * pow(1360, -1, N), 2, N))
