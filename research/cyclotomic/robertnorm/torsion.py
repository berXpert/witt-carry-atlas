"""Project the odd quotient. The calculated exponent does not use a height input."""

from orbit import base, data, odd_series, orbit
import sys

if not __debug__ or len(sys.argv) != 3 or sys.argv[2] not in ("1", "2", "3", "4"):
    raise SystemExit(
        "usage: python3 torsion.py /path/to/gp 1|2|3|4 (assertions required)"
    )
sys.path.insert(0, str(base / "pivot"))
import pivot as B

L = B.L


def verify_orientation(F, psi, h):
    old = L.series([[c % L.mod for c in pair] for pair in F], psi)
    reverse = L.R(L.P([int(a) * (-1) ** j for j, a in enumerate(old.a.coeffs())]))
    v = L.add(L.add(L.s, L.s), L.tr(L.s))
    assert old * h.at(v) == reverse * h**25
    print("Smoothing through degree", L.order - 1, "modulo", L.mod)


def main():
    F, psi = data(sys.argv[1])
    p, q = orbit(F)
    h = odd_series(L, p, q)
    assert int(h.a[7]) % 3 == 2 and not h.b
    if L.n == 1:
        verify_orientation(F, psi, h)
    B.verify()
    B.f = L.field()
    images = {name: B.cut(z) for name, z in B.maps()}
    # pivot.project doubles the projected class. Remove that factor.
    U = B.project(B.cut(h).a, images).pow_mod(pow(2, -1, L.N), B.f)
    M = B.cut(L.miller()).a
    B.Qinv = (
        -B.third(B.f.truncate(L.e)) * pow(int(B.f[L.e]), -1, L.mod)
    ).inverse_series_trunc(L.e)
    k = 0
    for index in range(1, L.n + 1):
        step = 3 ** (index - 1)
        digit = B.digit(U * M.pow_mod(k, B.f) % B.f, index)
        k += step * ((-digit * (-1) ** L.n) % 3)
    assert B.digit(U * M.pow_mod(k, B.f) % B.f, L.n) == 0
    print("N", L.N, "k", k, "j", 20 * k % L.N)

    return 20 * k % L.N


if __name__ == "__main__":
    j = main()
    # Compare only after recovery.
    archive = (base / "pivot/replay.txt").read_text().splitlines()
    assert j == int(
        [row.split()[-3] for row in archive if row.startswith("final candidates")][
            L.n - 1
        ]
    )
