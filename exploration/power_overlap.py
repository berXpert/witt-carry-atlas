"""Check the two tripling blocks and the full initial contributions.

Optional input is the output of exploration/power_tree.cpp with arguments 12 7.
Run with assertions enabled.
"""
from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
import sys

from tripling import binomials

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ternary/pairs"))
from ghost import responses


def check_quadratic():
    for v in range(1, 19):
        pairs = sum(Fraction(1, i*h) for h in range(2, v) for i in range(1, h))
        value = Fraction(16*81, v)*pairs
        residual = value + int(v in (9, 15))
        assert residual.numerator % 3 == 0, (v, value)


def check_scalar(g):
    """Check -Delta_(3g+2) through twice its first degree, both signs."""
    j = 3*g+2
    scale = 3**(j+3)
    mod = 3*scale
    q = 9**g
    rows = [binomials(3**i, mod) for i in range(j, j+4)]
    for degree in range(1, 54*q+1):
        num = 3*next(rows[2])-next(rows[3])
        if degree % 3 == 0:
            num += 9*next(rows[1])-27*next(rows[0])
        for b in (1, -1):
            want = int(degree in (27*q, 45*q))
            if g == 0 and degree == 54:
                want = b
            sign = 1 if degree % 2 else b
            assert (sign*num-want*scale) % mod == 0, (g, degree, b)
    print("both signs at j =", j, "through", 54*q)


def power(f, n, top):
    """Exact coefficients of y = f^n via f y' = n f' y, with f(0) a unit."""
    terms = [(i, x) for i, x in enumerate(f) if i and x]
    y = [f[0]**n]
    for k in range(1, top+1):
        num = sum(((n+1)*i-k)*x*y[k-i] for i, x in terms if i <= k)
        c, rem = divmod(num, k*f[0])
        assert rem == 0
        y.append(c)
    return y


def signed(r, b, arg, top):
    """Numerators of -D_r(b,arg) in positive degrees with divisor 3^(r+1)."""
    f = [b] + arg[1:]
    lo = power(f, 3**r, top)
    hi = power(f, 3**(r+1), top)
    return [3*a-c for a, c in zip(lo, hi)]


def representative(num, scale):
    num %= 3*scale
    if 2*num > 3*scale:
        num -= 3*scale
    return Fraction(num, scale)


def zero_input(g):
    # A string of g-1 zeros has degree 3^g-1, so this lift is complete.
    row = list(responses("0"*(g-1), 3**g-1))[g-1]
    return [-1 if x == 2 else x for x in row]


def check_pair(g):
    # At the first overlap, the initial Delta_2 uses the variable t^(9^g).
    q = 9**g
    m = 27*q
    base = signed(4, 1, [0, 1], 54)
    sub = signed(2, 1, [0, 1], 18)
    initial = [0]*(2*m+1)
    for i in range(1, 55):
        initial[i*q] = base[i] - (9*sub[i//3] if i % 3 == 0 else 0)
    j = 3*g+2
    y = zero_input(g)
    for b in (1, -1):
        upper = signed(j+2, b, y, 2*m)
        # Y(t^3) is a compatible lift of Y(t)^3.
        lower = signed(j, b, y, 2*m//3)
        scale = 3**(j+3)
        for i in range(1, 2*m+1):
            num = upper[i] - (9*lower[i//3] if i % 3 == 0 else 0)
            total = num + initial[i]*(scale//3**5)
            assert representative(total, scale) == int(i == 2*m), (g, b, i)
    print("pair at", m, "first residue +1 at", 2*m, "for both signs")


def check_sites():
    cases = [(1, 5, 0), (2, 5, Fraction(-2, 3)), (2, 6, -1), (2, 7, 1)]
    for g, k, want in cases:
        n = 2*k-2
        m = 3**k
        initial = signed(n, 1, [0, 1], m)[m]
        assert representative(initial, 3**(n+1)) == 1
        scale = 3**(n-g+1)
        num = signed(n-g, 1, zero_input(g), m)[m]
        assert representative(num, scale) == want
        print("prefix", "0"*(g-1)+"1", "at", m, "numerator", num % (3*scale),
              "mod", 3*scale, "combined", representative(scale+num, scale))


EXAMPLES = {
    "10000000": (2, 0), "10000001": (4, 1), "10000010": (4, 2),
    "0100000000": (2, 2), "0100000002": (4, 0), "0100000011": (10, 1),
}


def check_examples():
    for w, (d, c) in EXAMPLES.items():
        m = 3**(len(w)//2+1)
        row = list(responses(w, m))[len(w)]
        assert next(i for i, x in enumerate(row) if x) == d and row[m] == c, w
    print("independent ghost examples", len(EXAMPLES))


def check_tree(path):
    expected = {
        (5, "unit"): [1448, 1424, 1502, 145],
        (6, "unit"): [13126, 13246, 12994, 433],
        (7, "unit"): [118117, 118111, 118066, 1297],
        (7, "0unit"): [39335, 39053, 39710, 486],
        (6, "01"): [2172, 2226, 2163],
        (7, "01"): [19745, 19406, 19898],
    }
    totals = {key: [0]*len(row) for key, row in expected.items()}
    count = 0
    with path.open() as source:
        for count, line in enumerate(source, 1):
            w, d, coeff = line.split()
            if len(w) not in (8, 10, 12):
                continue
            k = len(w)//2+1
            group = "unit" if w[0] != "0" else "0unit" if w[1] != "0" else ""
            for key in (group, w[:2]):
                row = totals.get((k, key))
                if row is not None:
                    row[int(coeff[k])] += 1
                    if len(row) == 4:
                        row[3] = max(row[3], int(d))
                        assert 0 < int(d) < 3**k
    assert count == sum(3**i for i in range(13))
    assert totals == expected, totals
    for key, row in totals.items():
        print(key, row)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--tree", type=Path)
    args = parser.parse_args()
    check_quadratic()
    for g in range(5):
        check_scalar(g)
    for g in (1, 2):
        check_pair(g)
    check_sites()
    check_examples()
    if args.tree:
        check_tree(args.tree)
