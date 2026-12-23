"""Compute the lower Hilbert norm modulo cubes from the child Robert blocks."""

import json
import sys
import subprocess
from pathlib import Path

if not __debug__ or len(sys.argv) != 3 or sys.argv[2] not in ("1", "2", "3", "4"):
    raise SystemExit(
        "usage: python3 inverse.py /path/to/gp 2|3|4 (assertions required)"
    )

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pivot"))
import pivot as B
from pivot import L, P, R, compose, cut, norm, rotate, vec

E = L.e
e = E // 9
d = E // 2


def kernel(h, images):
    """Only the exponent modulo three matters in the product for the norm."""
    f = B.f

    def neg(x):
        return rotate(rotate(R(x))).a

    # delta^{-1} has real part 11 = -1 mod 3.
    x = norm(compose(h, images["delta"]))
    v = (h * neg(h).pow_mod(2, f) % f) * (x.pow_mod(2, f) * neg(x) % f) % f
    for l in range(L.n):
        v = v * norm(compose(v, images["tau" + str(l)])) % f
    return v


def blocks(h, images):
    f = B.f
    v = kernel(h, images)
    for l in range(L.n):
        z = images["gamma" + str(l)]
        assert not z.b
        first = compose(v, z).a
        second = compose(first, z).a
        if l < L.n - 1:
            v = v * first % f * second % f
    # first, second represent V_1 and V_2.  Norm(A) ~ V_2/V_1.
    return second * first.pow_mod(2, f) % f


def collect(a):
    for j in range(0, d, 3):
        a[E // 3 + j // 3] -= a[j]
        a[j] = 0
    return [x % 3 for x in a]


def high(w):
    """Reduce a class which is a cube modulo 3 to the high unit filtration."""
    assert int(w[0]) % 3 == 1
    w0 = [x % 3 for x in vec(w)]
    assert not any(w0[1::3]) and not any(w0[2::3])
    cube = P(w0[::3]).pow_mod(3, B.f)
    a = B.third(w - cube).mul_low(cube.inverse_series_trunc(d), d)
    digits = vec(a) + [0] * (d - len(a))
    ancestors = sum((-1) ** r * digits[d - 3**r] for r in range(2 * L.n + 2))
    reduced = collect(digits)
    assert reduced[-1] == ancestors % 3
    return reduced


def transfer(m):
    """Transfer the odd projection, including the high cube removals."""
    for j in range(0, d, 9 * m):
        sign = (-1) ** (j // (9 * m))
        for k, a in [
            (3 * m, -1),
            (6 * m, -1),
            (9 * m - 8, -m),
            (9 * m - 4, -2 * L.A * m),
            (9 * m, m * ((L.A**2 - 1) // 3)),
            (9 * m + 4, 2 * L.A * m),
            (9 * m + 8, L.A**2 * m),
        ]:
            index = j + k
            if index >= d:
                continue
            value = sign * a
            while index % 3 == 0:
                index = E // 3 + index // 3
                value = -value
            if index % 2:
                yield index, value % 3


def inverse(a):
    rows = {}
    last = -1
    for m in range(1, 3 * e // 2, 2):
        if m % 3 == 0:
            continue
        i = min(9 * m - 8, E // 3 + m)
        assert i > last
        last = i
        pivot = (-m if 9 * m - 8 < E // 3 + m else 1) % 3
        coeff = 0
        value = a[i] * pivot % 3
        for j, c in transfer(m):
            assert j >= i
            if j == i:
                coeff += c
            a[j] = (a[j] - value * c) % 3
        assert coeff % 3 == pivot and a[i] == 0
        if value:
            rows[m] = value
            k = 2 * m
            while k < 3 * e // 2:
                rows[k] = 3 - value
                k *= 2
    assert not any(a)
    return dict(sorted(rows.items()))


def source():
    B.verify()
    B.f = L.field()
    F, psi = map(
        json.loads,
        subprocess.check_output(
            [sys.argv[1], "-fq", Path(L.__file__).with_name("torsion.gp")]
        ).splitlines(),
    )
    h = cut(L.series(F, psi))
    assert not h.b
    images = {name: cut(z) for name, z in B.maps()}
    return h.a, images


if __name__ == "__main__":
    if L.n == 1:
        raise SystemExit("child index must be 2, 3 or 4")
    h, images = source()
    w = blocks(h, images)
    coefficients = high(w)
    top = coefficients[-1]
    rows = inverse(coefficients)
    assert rows.get(3 * e // 2 - 1, 0) == top
    print(json.dumps(rows))
