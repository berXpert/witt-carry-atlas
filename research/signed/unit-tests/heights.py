"""Independent arithmetic on all supplied point pairs. No PARI in this check."""
import ast
import re
import sys
from fractions import Fraction as Q
from math import comb, gcd, isqrt
from pathlib import Path

base = Path(__file__).resolve().parent
sys.path.insert(0, str(base.parents[1] / "cyclotomic/heights"))
import bernardi as h


def read(path):
    for line in path.read_text().splitlines():
        if not line.startswith("["):
            continue
        data, points = line.split("] [[")
        pairs = ast.literal_eval(re.sub(r"-?\d+(?:/\d+)?", r"'\g<0>'", "[[" + points))
        yield ast.literal_eval(data + "]"), [tuple(map(Q, p)) for p in pairs]


def height(T):
    x, y = T
    assert y*y == x**3 + h.A*x
    x, y = h.add(T, T)
    x, y = h.add((x, y), (x, y))
    e = isqrt(x.denominator)
    assert e*e == x.denominator and e**3 == y.denominator and e % 3 == 0
    # Singular affine reductions at primes dividing 2d satisfy both partials = 0.
    assert gcd(gcd(3*x.numerator**2 + h.A*e**4, 2*y.numerator), -2*h.A) == 1
    t = -x/y
    # The primitive series have bounded losses. Evaluate on a higher lift of t.
    s = t.numerator * pow(t.denominator, -1, 3**20) % 3**20
    L, S = h.formal(Q(s))
    B = 2*(h.log_unit(e/t)-S)*pow(16, -1, h.M) % h.M
    return L*pow(4, -1, h.M) % h.M, B


def regulator(d, P, Q0):
    h.A = -d*d
    (l, a), (t, c), (plus, f), (minus, g) = map(height, (
        P, Q0, h.add(P, Q0), h.add(P, (Q0[0], -Q0[1]))))
    assert (l+t-plus) % h.M == (l-t-minus) % h.M == (f+g-2*a-2*c) % h.M == 0
    b = (f-a-c)*pow(2, -1, h.M) % h.M
    Y = (a*c-b*b) % h.M
    Z = (2*b*l*t-a*t*t-c*l*l) % h.M
    assert Y % 9 == Z % 27 == 0
    u = (9**3-1)//4
    v = 3*u+1
    m = 729
    F = h.residue(Q(comb(2*u,u), comb(2*v,v))) * pow(d*d*pow(4,-1,m),u-v,m) % m
    L = h.log_unit(Q(4))//3
    r, s = Y//9, Z//27*pow(F,-1,m)
    return [(2*r+6*s)*pow(L,-2,m) % m, (2*r-2*s)*pow(L,-2,m) % m]


def verify(path):
    for row, points in read(path):
        d = row[0]
        result = regulator(d, *points)
        assert result == row[4], (d, result, row[4])
        yield row


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    for path in [base.parent / "quartic/replay.txt", base / "replay.txt"]:
        print(path.parent.name, len(list(verify(path))), "signed height pairs modulo 729")
