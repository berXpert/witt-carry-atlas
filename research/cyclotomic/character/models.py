"""Audit inversion in finite group rings and the scalar-orbit second moment."""

from math import gcd
from pathlib import Path
from flint import fmpz_mat, fmpz_poly


def artin_map():
    # Cleared triplication in t = cs, for c^4 = -A.
    X = fmpz_poly([0, 1])
    y, z = X - 1, X + 1
    num = -y * (3*z**8 - 6*y**4*z**4 - y**8)
    den = z * (z**8 + 6*y**4*z**4 - 3*y**8)
    assert num + den == 8*(X**9 - 12*X**7 + 30*X**5 + 36*X**3 + 9*X)
    assert den - num == 8*(9*X**8 + 36*X**6 + 30*X**4 - 12*X**2 + 1)
    print("Nine-preimage polynomial identity verified over Z.")


def index(coeff, extra):
    # Coordinates gamma^j - 1 (1 <= j < m) on the augmentation ideal.
    m = len(coeff)
    assert sum(coeff) % m == 0
    rows = [[coeff[(j-k) % m] for j in range(1, m)] for k in range(m)]
    rows.extend([m*int(j == k) for j in range(1, m)] for k in range(1, m))
    if extra:
        rows.append([coeff[-j] for j in range(1, m)])
    S = fmpz_mat(rows).snf()
    assert all(S[j, j] == 1 for j in range(m - 2))
    return int(S[m-2, m-2])


def inverted():
    log = (Path(__file__).resolve().parents[1] / "vanishing/replay.txt").read_text()
    assert log.splitlines()[-1] == "blocks [0, 1, 2] mass 0 first moment 2"
    # H = 2 gamma + gamma^2 mod 3, beta = -b_1 = 1 mod 3.
    base = [1, 1, 1]
    assert index(base, False) == index(base, True) == 3
    print("Cubic Hilbert input, index 3, inverse class order 1.")
    X = fmpz_poly([-1, 1])
    for r in range(1, 5):
        m = 3**r
        orders = []
        for h in range(1, r + 1):
            # Models with a prescribed slope, plus higher terms.
            D = X * (3**h + X * (1 + 2*X + X**4))
            coeff = [0]*m
            for i, v in enumerate(D.coeffs()):
                coeff[i % m] = (coeff[i % m] + int(v)) % m
            assert index(coeff, False) == m
            g = index(coeff, True)
            assert g == 3**h
            orders.append(m//g)
        print("Smith models", m, "inverse orders", orders)


def moments():
    # Cyclic character modules stable under q with eta = b chi, b^2 = 0.
    # Also test the two free generators and the zero pair.
    for r in range(1, 7):
        m = 3**r
        cases = [(1, 0, b, 0) for b in range(m) if b*b % m == 0]
        cases += [(1, 0, 0, 1), (0, 0, 0, 0)]
        for a, b, c, d in cases:
            q = -2
            deg = m//gcd(m, a, b)
            e = m//gcd(m, (q-1)*a+q*c, (q-1)*b+q*d)
            assert deg % e == 0 and deg <= 9*e
            seen = {}
            for j in range(m):
                v = pow(q, j, m)
                point = (v*(a+j*c) % m, v*(b+j*d) % m)
                assert point not in seen or seen[point] == j % e
                seen.setdefault(point, j)
            assert len(seen) == e
        print("Orbit models", m, "cases", len(cases))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    artin_map()
    inverted()
    moments()
