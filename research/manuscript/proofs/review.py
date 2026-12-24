"""Exact finite checks for the independent 13B–C review. Python standard library."""
import json
from itertools import combinations
from math import comb
from pathlib import Path

ARCHIVE = Path(__file__).resolve().parents[2] / "cyclotomic/vela/theta.json"


def jet(indices, bound):
    """Coefficients of the shifted product, truncated at the inclusive bound."""
    d = [1] + [0]*bound
    for n in indices:
        q = 3**(n-1)
        c = [3] + [comb(q, j) + comb(2*q, j) for j in range(1, bound+1)]
        d = [sum(d[i]*c[j-i] for i in range(j+1)) for j in range(bound+1)]
    return d


def column_check(indices, bound):
    """Check the first failed division on each basis displacement at both budgets."""
    m = len(indices)
    e = 2*3**(min(indices)-1)
    d = jet(indices, bound)
    assert d[0] == 3**m
    # Compute the action of D^{-1} on a single 3^M, using integral coefficients.
    M = m + bound//e
    column = []
    for j in range(bound+1):
        a = 3**M if j == 0 else 0
        a -= sum(d[j-i]*v for i, v in enumerate(column))
        q, rem = divmod(a, d[0])
        assert rem == 0
        column.append(q)

    for r in range(bound+1):
        for i in range(r+1):
            h = (r-i)//e
            # Input 3^(m+h) T^i permits integral division through r inclusive.
            scale = 3**(M-m-h)
            assert all(t % scale == 0 for t in column[:r-i+1])
            # At one trit less the first nonintegral quotient is at i+h*e.
            assert all(t % (3*scale) == 0 for t in column[:h*e])
            assert (column[h*e]//scale - (-1)**h) % 3 == 0
    return comb(bound+2, 2)


def divide_layer(row, i):
    """Divide by the sparse unshifted Φ in ascending Y powers, checking the tail."""
    q = 3**(i-1)
    work = row[:]
    width = len(row)-2*q
    assert width > 0
    for j in range(width):
        work[j+q] -= work[j]
        work[j+2*q] -= work[j]
    assert not any(work[width:])
    return work[:width]


def fold(row, n):
    """Compute in the finite cyclic group ring before the shift."""
    size = 3**n
    return [sum(row[i::size]) for i in range(size)]


def primitive(row, n):
    """Evaluate in Z[Y]/Φ_{3^n}, in the basis through degree 2·3^(n−1)−1."""
    a = fold(row, n)
    q = len(a)//3
    return [a[i]-a[2*q+i % q] for i in range(2*q)]


def multiply_opposite(row, n):
    out = [(-1)**(n//2+1)*a for a in row]
    for i in range(n-1, 0, -2):
        q = 3**(i-1)
        enlarged = [0]*(len(out)+2*q)
        for j, a in enumerate(out):
            for k in (j, j+q, j+2*q):
                enlarged[k] += a
        out = enlarged
    return out


def check_packet(rows):
    last = len(rows)-1
    for n in range(last-1):
        # Verify the level indices and denominators without a symbol package.
        m = 3**(n+1)
        assert len(rows[n+2]) == 3*m
        for i in range(m):
            assert pow(4, i, m) == pow(4, i % (m//3), m)
            for k in (1, 2):
                assert pow(4, i+k*m, 9*m) == (pow(4, i, 9*m) + k*3*m) % (9*m)
        assert fold(rows[n+2], n+1) == [-x for x in rows[n]]*3
    # Only the last two rows provide quotients. Compare with all levels below.
    for top in (last-1, last):
        p = [(-1)**(top//2+1)*a for a in rows[top]]
        for i in range(top-1, 0, -2):
            p = divide_layer(p, i)
        for n in range(top, -1, -2):
            candidate = multiply_opposite(p, n)
            assert fold(candidate, n) == rows[n]
            if n:
                assert primitive(candidate, n) == primitive(rows[n], n)
                assert any(primitive(multiply_opposite([1], n), n))


def quadratic_rows(rows):
    for n, row in enumerate(rows[1:], 1):
        p = [(-1)**(n//2+1)*a for a in row]
        for i in range(n-1, 0, -2):
            p = divide_layer(p, i)
        # Top degree equals deg D_n if the final coefficient does not vanish.
        p0, p1, p2 = (sum(comb(j, k)*v for j, v in enumerate(p)) for k in range(3))
        d0, d1, d2 = jet(range(n, 0, -2), 2)
        assert d0 == 3**((n+1)//2) and p0 == p1 % d0 == d1 % d0 == 0
        raw = p2-p[-1]*d2
        r0 = -p[-1]*d0
        carried = (raw - (r0//3 if n % 2 else 0)) % d0
        assert carried == p2 % d0
        if n == 3:
            assert (p0, p1, p2) == (0, 54, 668)
            assert (r0, p1-p[-1]*d1, raw) == (-18, -126, -634)
        print(n, d0, raw % d0, carried, p2 % d0)


def controls():
    # Three copies of the minimum layer destroy the expected extra trit.
    assert jet((1, 1, 1), 2) == [27, 81, 108]
    # The geometric series 1+Y+Y^2 is invisible at primitive level one.
    changed_row = [1, 1, 1]
    assert primitive(changed_row, 1) == [0, 0]
    trace_error = fold(multiply_opposite(changed_row, 3), 2)
    assert trace_error == [1]*9 and any(trace_error)
    # F+=(Y-1)Φ_3Φ_27 vanishes against the first two odd rows, then survives.
    f = [-1, 1]
    for q in (1, 9):
        f = [x+y+z for x, y, z in zip(f+[0]*(2*q), [0]*q+f+[0]*q, [0]*(2*q)+f)]
    for n in (1, 3):
        assert not any(fold(multiply_opposite(f, n), n))
    assert any(primitive(multiply_opposite(f, 5), 5))


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    cases = sum(column_check(indices, 60)
                for size in range(1, 6) for indices in combinations(range(1, 6), size))
    print(cases, "precision columns, 31 products, degrees 0 through 60")
    archive = json.loads(ARCHIVE.read_text())
    rows = [[0]] + [archive[str(n)] for n in range(1, 9)]
    check_packet(rows)
    print("E34 layers 0 through 8, top pair reconstructs all rows")
    print("level modulus raw carried augmented")
    quadratic_rows(rows)
    # Every basis input on the odd and even branch through Y^8, including constants.
    for index in range(9):
        for branch in (0, 1):
            check_packet([fold(multiply_opposite([0]*index+[int(n % 2 == branch)], n), n)
                          for n in range(7)])
    controls()
    print("18 synthetic pairs through layer 6, missing trace and finite cutoff controls passed")


if __name__ == "__main__":
    main()
