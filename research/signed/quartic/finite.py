"""Recover both centered quartics modulo nine via exact Manin sums."""

import sys
from pathlib import Path

base = Path(__file__).resolve().parent
sys.path.insert(0, str(base.parent / "atlas"))
from audit import kernel
from symbols import divide, modulus, moment, path, solve


def branch(d, n, table, m=9):
    delta, weights = kernel(d)
    b = 3**(n+1)
    # The integral Manin table has central value 1, rather than 1/4.
    den = 2 if delta == d else 4
    row = [
        sum(sign * sum(table[j] for j in path(a*delta + b*u, b*delta))
            for u, sign in weights)
        for a in (pow(4, j, b) for j in range(3**n))
    ]
    assert sum(row) == 0
    p = [(-1)**(n//2+1)*x for x in row]
    for i in range(n-1, 0, -2):
        p = divide(p, i)
    L = modulus(range(n, 0, -2))
    z, rem = divmod(moment(p, 1), sum(L))
    assert rem == 0 and all(moment(L, j) % m == 0 for j in range(3))
    return [(moment(p, j) - z*moment(L, j-1))*pow(den, -1, m) % m for j in (2, 4)]


def verify(rows):
    table = solve()
    for d, k, H, A, R, J, C, D, Q, B in rows:
        # Compute h by a finite search independent of PARI's 3-adic logarithm.
        N = (32 if d % 2 else 16)*d*d
        h, = [i for i in range(9) if N*pow(4, i, 27) % 27 in (1, 26)]
        out = []
        for i, n in enumerate((5, 4)):
            a, j = branch(d, n, table)
            t = (h + (3-2*i)*pow(4, -1, 9)) % 9
            c = (j-(t-2)*(t-4)*a*pow(8, -1, 9)) % 9
            assert [a, j, t, c] == [u[i] % 9 for u in (A, J, H, C)], d
            out.append((a, c))
        (a, c), (b, e) = out
        assert (c*b-e*a) % 9 == Q % 9, d
        if d in (371, 386, 731):
            # Only the delayed sign needs a deeper layer. The pivot's
            # quartic is multiplied by 3 | A_delayed.
            i = 1 if d == 371 else 0
            a, j = branch(d, (7, 6)[i], table, 27)
            # The lift of t modulo 9 suffices since 3 divides a.
            t = h + (3-2*i)*pow(4, -1, 9)
            c = (j-(t-2)*(t-4)*a*pow(8, -1, 27)) % 27
            assert [a, j, c] == [u[i] % 27 for u in (A, J, C)], d
            b, e = out[1-i]
            assert a % 3 == c % 3 == 0
            q = (-1)**i * (c*b-e*a) % 27
            assert q == Q % 27
            print(d, "analytic determinant mod 27", q)
    print(f"Independent finite layers 5/4 match all {len(rows)} analytic quartics modulo 9.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    from readout import records
    verify(records())
