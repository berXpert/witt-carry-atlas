"""Independent exact reflection and balanced moment checks for Chapter 14.2."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "cyclotomic" / "vela"))
from symbols import path, solve

# D is the squarefree twist parameter, d the character conductor, N the curve conductor.
cases = [(299, 1196, 32*299**2), (154, 616, 16*154**2), (257, 257, 32*257**2)]
nodes = [(1, 0), (0, 1), (1, 1), (1, -1)]


def legendre(u, p):
    v = pow(u, (p-1)//2, p)
    return -1 if v == p-1 else v


def character(D, u):
    if D == 257:
        return legendre(u, 257)
    if u % 2 == 0:
        return 0
    if D == 154:
        return (-1)**((u*u-1)//8 % 2) * legendre(u, 7) * legendre(u, 11)
    assert D == 299
    return (-1)**((u-1)//2 % 2) * legendre(u, 13) * legendre(u, 23)


def residue(q, m):
    return q.numerator * pow(q.denominator, -1, m) % m


def moment(row, j):
    return sum(comb(i, j)*v for i, v in enumerate(row))


def shift(N, n):
    m = 3**n
    return next(i for i in range(m) if N * pow(4, i, 3*m) % (3*m) in (1, 3*m-1))


def predict(diff):
    a, b, c, d = diff
    tests = tuple(2*t % 3 for t in (a+c+d, b+c-d, c-d, c+d))
    degree = next((4+2*j for j, x in enumerate(tests) if x), None)
    return tests, degree


def audit(table, D, d, N):
    units = [(u, character(D, u)) for u in range(d) if character(D, u)]
    assert sum(e for u, e in units) == 0
    assert all(e == character(D, -u) for u, e in units)

    def symbol(a, b):
        total = sum(e * sum(table[j] for j in path(a*d+b*u, b*d)) for u, e in units)
        return Fraction(total, 2 if d == D else 4)

    assert symbol(0, 1) == 0
    h = shift(N, 3)
    mid = h * pow(2, -1, 27) % 27

    def small(x, y, z):
        j = (mid+x+3*y+9*z) % 27
        return symbol(pow(4, j, 81), 81)

    diff = tuple(residue(small(x, y, 1) - small(x, y, -1), 3) for x, y in nodes)
    tests, prediction = predict(diff)
    print("D", D, "N", N, "h mod 27", h, "fixed index", mid)
    print("differences", diff, "tests", tests, "predict", prediction)

    # Independently check the prediction with all the symbols and ordinary moments.
    rows = []
    for n in range(4):
        m = 3**n
        row = [symbol(pow(4, i, 3*m), 3*m) for i in range(m)]
        assert not sum(row)
        assert row == [row[(h-j) % m] for j in range(m)]
        if n >= 2:
            assert all(sum(row[j::m//3]) == -rows[n-2][j % (m//9)]
                       for j in range(m//3))
        rows.append(row)
    assert all(residue(a, 3) == 0 for a in rows[1])
    assert any(residue(a, 3) != 0 for a in rows[3])

    for n, H, b, m in [(3, h+Fraction(3, 4), 6, 9), (2, h+Fraction(1, 4), 2, 3)]:
        row = rows[n]
        a2 = residue(moment(row, 2)/3, m)
        raw = [residue(moment(row, j), 3) for j in range(3**n)]
        order = next(j for j, v in enumerate(raw) if v) - b
        assert a2 % 3 == raw[b+2]
        assert raw[b+3] == residue(a2*(H/2 - 1), 3)
        c2 = residue(raw[b+4] - (H/2 - 1)*(H/2 - 2)*a2/2, 3)
        if n == 3:
            assert a2 in (3, 6) and prediction == order
            assert c2 == tests[0]
        else:
            assert a2 and order == 2
        print("level", n, "a2 mod", m, "=", a2, "c2 mod 3 =", c2, "degree", order)

    # All centered moments in natural order of their balanced-digit weights.
    grid = [(x, y, z, rows[3][(mid+x+3*y+9*z) % 27])
            for x, y, z in product((-1, 0, 1), repeat=3)]
    moments = [sum(v*x**(j % 3)*y**(j//3 % 3)*z**(j//9)
                   for x, y, z, v in grid) for j in range(27)]
    assert not any(moments[1::2])
    assert tuple(residue(v, 3) for v in moments[10:17:2]) == tests
    assert next(j for j, v in enumerate(moments) if residue(v, 3)) == 6+prediction


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    table = solve()
    for case in cases:
        audit(table, *case)
    # Finite controls. With zero lower trace and even reflection, all
    # top differences occur in synthetic rows. No modularity is assumed.
    counts = Counter()
    for vec in product(range(3), repeat=4):
        row = [0]*27
        for (x, y), t in zip(nodes, vec):
            offset = x+3*y
            for side in (-1, 1):
                row[13+side*(offset+9)] = t
                row[13+side*offset] = -t
        assert row == row[::-1] and not any(sum(row[j::9]) for j in range(9))
        first = next((j-6 for j in range(27) if moment(row, j) % 3), None)
        assert first == predict(vec)[1]
        counts[first] += 1
    assert counts == {4: 54, 6: 18, 8: 6, 10: 2, None: 1}
    print("Synthetic rows (4, 6, 8, 10, zero)", *(counts[i] for i in (4, 6, 8, 10, None)))
