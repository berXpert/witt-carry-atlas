"""Check supplied 14.3 data and generate the valuation table."""

import ast
import csv
import re
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

base = Path(__file__).resolve().parent


def records():
    rows = []
    for line in (base / "replay.txt").read_text().splitlines():
        data, points = line.split("] [[", 1)
        row = ast.literal_eval(data + "]")
        d = row[0]
        P = ast.literal_eval(re.sub(r"-?\d+(?:/\d+)?", r"'\g<0>'", "[[" + points))
        assert len(P) == 2
        for pair in P:
            x, y = map(Fraction, pair)
            assert y*y == x**3 - d*d*x
        rows.append(row)
    return rows


def old_rows():
    result = {}
    for line in (base.parent / "determinant/replay.txt").read_text().splitlines():
        if line.startswith("["):
            d, k, H, R, raw, U, c, V, Q = ast.literal_eval(line)
            result[d] = [d, k, H, raw[0], R, raw[2], c[1], V[1], Q[1], U[1]]
    assert len(result) == 8
    return result


def valuation(x):
    # Never silently convert a zero residue to a valuation.
    assert 0 < x < 729
    v = 0
    while x % 3 == 0:
        v += 1
        x //= 3
    return v


def det(a, b):
    return (a[0]*b[1] - a[1]*b[0]) % 729


def main():
    rows = records()
    with (base.parent / "atlas/atlas.csv").open() as f:
        atlas = csv.reader(f)
        next(atlas)
        table = {int(d): list(map(int, rest)) for d, *rest in atlas}
    assert len(rows) == 38 and [r[0] for r in rows] == list(table)
    old = old_rows()
    misses, shared, units = [], [], Counter()
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow("d,lambda_plus,lambda_minus,vR_plus,vR_minus,s,vC_plus,vC_minus,"
                 "D_mod729,Q_mod729,vD,vD_primitive,delayed_sign,prediction".split(","))
    for row in rows:
        d, k, H, A, R, J, C, D, Q, cubic = row
        if d in old:
            assert old.pop(d) == row
        lam = table[d][:2]
        assert [x % 27 for x in A] == table[d][4:]
        assert (2*(H[0]-H[1])-1) % 729 == 0
        assert k % 3 and [k*r % 729 for r in R] == A
        assert (4*cubic-A[0]*R[1]) % 729 == 0
        for i in (0, 1):
            assert (8*(J[i]-C[i])-(H[i]-2)*(H[i]-4)*A[i]) % 729 == 0
            if lam[i] <= 4:
                assert (A if lam[i] == 2 else C)[i] % 3 == table[d][2+i]
            else:
                assert A[i] % 3 == C[i] % 3 == 0
        assert det(A, R) == 0 and det(C, R) == D and det(C, A) == Q == k*D % 729
        a, b = map(valuation, R)
        c, e = map(valuation, C)
        s = min(a, b)
        if s:
            shared.append(d)
        v = valuation(D) - s
        assert v == valuation(Q) - s
        t, u = c+b-s, e+a-s
        assert v >= min(t, u) if t == u else v == min(t, u)
        if a == b:
            assert lam == [2, 2]
            units[v] += 1
            sign = target = ""
        else:
            i = 0 if a > b else 1
            sign = "+-"[i]
            target = (lam[i]-4)//2
            assert (v == 0) == (lam[i] == 4)
            if v != target:
                misses.append(d)
                assert target == 1 and s == 0 and Q % 9 == 0
        out.writerow([d, *lam, a, b, s, c, e, D, Q, v+s, v, sign, target])
    assert not old and shared == [323, 674, 866]
    assert misses == [371, 386, 731]
    assert units == {0: 10, 1: 5, 2: 1, 3: 1, 4: 1}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    main()
