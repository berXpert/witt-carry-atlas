"""Determine analytic quartic valuations from independent, truncated raw jets."""

import csv
from ast import literal_eval
import sys
from collections import Counter
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "quartic"))
from readout import records


def val(z, limit=6):
    """Capped valuation, including zero."""
    for j in range(limit):
        if z % 3:
            return j
        z //= 3
    return limit


def conductor_test(N, a, x, b, y, B):
    """First failing conductor congruence, or the lower bound B."""
    exponent = 16 * (x*b - y*a) + 5*a*b
    for j in range(B):
        m = 3**(j+2)
        residue = pow(N, 2*a*b, m) * pow(4, exponent, m) % m
        if residue != 1:
            assert residue % (m//3) == 1
            return j, (residue-1)//(m//3)
    return B, None


def measure(N, read, precision):
    """read(k,l) supplies only the requested A+, J+, A-, J- residues."""
    assert N % 3
    k, l = 0, 1
    while k+1 <= precision and l <= precision:
        a, x, b, y = read(k, l)
        e = min(val(a, k), val(x, k))
        f = min(val(b, l), 1+val(y, l))
        B = min(k+f, l+e)
        q, digit = conductor_test(N, a, x, b, y, B)
        if digit is not None:
            return q, digit, k, l
        if B < k+l:
            k, l = k + int(k+f == B), l + int(l+e == B)
        else:
            # The potential term -ya at depth k+l-1 has vanished.
            assert a == 0 or y == 0
            k, l = k + int(a == 0), l + int(y == 0)
    raise ValueError("inconclusive at supplied precision")


def predict(N, A, J, precision=6):
    def read(k, l):
        return A[0] % 3**(k+1), J[0] % 3**k, A[1] % 3**l, J[1] % 3**l
    return measure(N, read, precision)


def test_synthetic():
    for h in range(3):
        N = pow(4, -h, 27)
        for a, x, b, y in product(range(9), repeat=4):
            value = 16*(x*b-y*a) + (5-2*h)*a*b
            q = val(value, 2)
            if q == 2:
                continue
            q0, digit, k, l = predict(N, (a, b), (x, y), 3)
            assert (q0, digit) == (q, (value//3**q) % 3)
            assert k == q+1-min(val(b), 1+val(y))
            assert l == q+1-min(val(a), val(x))
    try:
        predict(1, (1, 1), (0, 5*pow(16, -1, 729) % 729))
    except ValueError:
        return
    raise AssertionError("a zero residue was reported as a finite valuation")


def finite_splits():
    """Undo centering in the older exact finite jets, independent of R."""
    path = Path(__file__).resolve().parents[1] / "contact" / "jets.txt"
    result = {}
    for line in path.read_text().splitlines():
        d, m, (a, c), (b, e), q = literal_eval(line)
        N = (32 if d%2 else 16)*d*d
        h, = (i for i in range(m) if N*N*pow(4, 2*i, 3*m) % (3*m) == 1)

        def raw(coef, leading, j):
            H = h + j*pow(4, -1, m)
            return (coef + (H-2)*(H-4)*leading*pow(8, -1, m)) % m

        x, y = raw(c, a, 3), raw(e, b, 1)
        delta = (x*b-y*a) % m
        corr = (5-2*h)*a*b*pow(16, -1, m) % m
        assert (delta+corr) % m == q
        result[d] = (m, delta, corr)
    assert len(result) == 8
    assert result[386] == (81, 0, 27) and result[731] == (27, 18, 0)
    assert result[371] == (27, 9, 9) and result[265] == (243, 70, 11)
    return result


def check():
    rows = records()
    assert len(rows) == 38
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow("d,plus_layer,minus_layer,power_digit,vQ,primitive_vD,delta_trits,raw_depth,mu,correction_depth,lower_term,gain".split(","))
    hist, cases, gains = Counter(), Counter(), Counter()
    exact = finite_splits()
    for d, _, _, A, R, J, C, D, Q, _ in rows:
        N = (32 if d%2 else 16)*d*d
        q, digit, k, l = predict(N, A, J)
        assert q == val(Q) < 6 and digit == Q//3**q % 3
        assert k == q+1-min(val(A[1]), 1+val(J[1]))
        assert l == q+1-min(val(A[0]), val(J[0]))
        hist[q] += 1

        # Transfer the prediction via a common primitive coordinate.
        s, r = min(map(val, A)), min(map(val, R))
        pivot = next(i for i in range(2) if val(A[i]) == s and val(R[i]) == r)
        delta = A[0]*R[1]-A[1]*R[0]
        need = max(0, q+r+1-val(C[pivot]))
        assert need <= val(delta)
        assert val(D) == q+r-s < 6

        a, b = A
        x, y = J
        raw = x*b-y*a
        u = val(raw)
        assert max(u, val(a), val(b)) < 6
        mu = val((32*N)**2 - 1, 64) - 1
        assert mu < 63
        w = mu + val(a) + val(b)
        if d in exact:
            m, alpha, beta = exact.pop(d)
            assert raw % m == alpha and (Q-raw) % m == beta
        case = "raw" if u < w else "correction" if u > w else "tie"
        gain = q-min(u, w)
        cases[case] += 1
        if case == "tie":
            gains[gain] += 1
        else:
            assert gain == 0
        out.writerow([d, 2*k+1, 2*l, digit, q, q-s, need, u, mu, w, case, gain])
    assert not exact
    assert cases == {"raw": 21, "correction": 5, "tie": 12}
    assert gains == {0: 5, 1: 6, 4: 1}
    assert hist == {0: 19, 1: 11, 2: 5, 3: 2, 4: 1}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    test_synthetic()
    check()
