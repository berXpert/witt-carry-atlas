"""Parent prediction from the rational recurrence. No child unit or observed exponent."""

import json
import subprocess
import sys
from pathlib import Path

base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base / "pivot"))
import pivot as B
from pivot import L, P, R, cut, n, e, N, vec
from local import tr, W, A

B.verify()
# Keep the parent polynomial. Lift field precision and projection exponents separately.
L.mod = B.mod = 9 * N
L.order = (n + 2) * e
L.s = B.s = s = R(P([0, 1]))
L.i = B.i = R(0, 1)
f = B.f = L.field()
B.N = 3 * N
B.Qinv = (-B.third(f.truncate(e)) * pow(int(f[e]), -1, L.mod)).inverse_series_trunc(e)


def child_miller():
    """First use f_{3,-X} on the divisor, then conjugate the parent by [-1]."""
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
        return line * secant / ((1 - u**2 * x) * (1 - tr(z) ** 2 * x))

    f3 = stage(578, 13872) / stage(0, 0)
    m = cut(L.miller())
    assert not m.b and not f3.b
    reflected = B.rotate(B.rotate(m)).a
    return cut(f3).a.pow_mod(N, f) * reflected % f


def parent_unit():
    gp = (base / "local" / "torsion.gp").read_text().replace("243", str(L.mod))
    F, psi = map(
        json.loads,
        subprocess.check_output([sys.argv[1], "-fq"], input=gp.encode()).splitlines(),
    )
    h = cut(L.series(F, psi))
    assert not h.b
    images = {key: cut(z) for key, z in B.maps()}
    return B.project(h.a, images)


def extract(value):
    root = value
    for p in range(n + 2, 2, -1):
        root, depth, defect = B.root(root, p)
        assert not defect and depth >= p * e
    assert L.leading(value - root.pow_mod(N, f))[0] >= L.order
    return root


def rows(root):
    """Extract a full norm prediction from one parent root."""
    # The low ordinary exponents come from the logarithmic derivative.
    sD = P([j * a for j, a in enumerate(vec(root))])
    low = vec(sD.mul_low(root.inverse_series_trunc(e), e))
    low += [0] * (e - len(low))
    out = {}
    for j in range(1, e):
        if j % 3 == 0:
            continue
        a = (low[j] * j) % 3
        if a:
            out[j] = a
            for k in range(2, (e - 1) // j + 1):
                low[k * j] -= (-1) ** (k - 1) * a * j

    # Form the product of low rows with the first three elementary symmetric sums.
    cutoff = 3 * e // 2
    assert out and 4 * min(out) >= cutoff

    def powers(k):
        digits = [0] * cutoff
        for j, a in out.items():
            if k * j < cutoff:
                digits[k * j] = a
        return P(digits)

    a, b, c = map(powers, [1, 2, 3])
    a2 = a.mul_low(a, cutoff)
    inv2 = (L.mod + 1) // 2
    prod = (
        1 + a + inv2 * (a2 - b + B.third((a2 - 3 * b).mul_low(a, cutoff) + 2 * c))
    ) % f

    # The residual is a cube modulo 3. Divide it out to reach the high range.
    mod3 = vec(root.mul_low(prod.inverse_series_trunc(e), e))
    assert all(v % 3 == 0 for j, v in enumerate(mod3) if j % 3)
    den = prod * P([v % 3 for v in mod3[::3]]).pow_mod(3, f) % f
    high = B.third(root - den).mul_low(den.inverse_series_trunc(e // 2), e // 2)
    digits = vec(high) + [0] * (e // 2 - len(high))
    for j in range(0, e // 2, 3):
        digits[j // 3 + e // 3] -= digits[j]
        digits[j] = 0
    for j, x in enumerate(digits):
        if x % 3:
            out[e + j] = x % 3
    return out


if __name__ == "__main__":
    m = child_miller()
    u = parent_unit()
    L.n = n + 1  # leading() must read n+2 coefficient digits, after L.miller().
    from strict import exponent

    b = (-1) ** (n + 1) * exponent(n + 1)[-1] % (3 * N)
    x = extract(u * m.pow_mod(b, f) % f)
    prediction = rows(x)
    tau = 3 * e // 2 - 1
    _, depth, pivot = B.root(m, 2)
    assert (depth, pivot) == (tau, pow(-1, n + 1, 3))
    if n <= 3:
        assert (
            json.dumps(prediction)
            == (base / "strictnorm" / f"norm{n}.json").read_text().strip()
        )
    top = prediction.get(tau, 0)
    print(
        "N", N, "e", e, "field precision", L.mod, "cutoff", n * e + 3 * e // 2, "b", b
    )
    print(
        "rows",
        len(prediction),
        "first",
        min(prediction),
        "last",
        max(prediction),
        "top",
        top,
        "M' pivot",
        pivot,
    )
    print(
        "candidate/top",
        [((b + N * j) % (3 * N), (top + j * pivot) % 3) for j in range(3)],
    )
    if n == 4:
        assert (
            json.dumps(prediction)
            == Path(__file__).with_name("norm4.json").read_text().strip()
        )
