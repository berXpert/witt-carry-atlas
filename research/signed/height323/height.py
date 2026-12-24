"""Check E323's strict line and signed regulator without an L-value input."""
from fractions import Fraction as Q
from math import comb, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "cyclotomic"))
from independent.regulator import log3, residue, unit_product

A = -323**2
P = Q(7225, 16), Q(429165, 64)
S = Q(8993, 16), Q(697935, 64)
k = 27
L = k + 4
M = 3**L


def add(p, q):
    x, y = p
    u, v = q
    slope = (3*x*x + A)/(2*y) if p == q else (v-y)/(u-x)
    X = slope*slope - x - u
    return X, slope*(x-X) - y


def value(p, m):
    x, y = p
    assert y*y == x**3 + A*x
    for _ in range(m.bit_length()-1):
        x, y = add((x, y), (x, y))
    assert y*y == x**3 + A*x
    e = isqrt(x.denominator)
    assert e**2 == x.denominator and e**3 == y.denominator and not e % 3
    for prime, singular_x in [(2, 1), (17, 0), (19, 0)]:
        assert not (e % prime and (x.numerator - singular_x*x.denominator) % prime == 0
                    and y.numerator % prime == 0)
    t = -x/y
    w = [comb(2*i, i)*A**i for i in range(17)]
    h = [1] + [Q(-w[i], 2*(4*i-1)) for i in range(1, len(w))]
    z = sum(w[i]*t**(4*i+1)/(4*i+1) for i in range(len(w)))
    ls = sum(t**(4*i)/(4*i)*sum(h[j]*w[i-j] for j in range(i+1))
             for i in range(1, len(w)))
    return residue(z/m, M), residue(Q(2, m*m)*(log3(e/t, L) - ls), M)


def frobenius(j):
    u = (9**j-1)//4
    v = 3*u+1
    m = 3**k
    return (pow(residue(Q(-A, 4), m), u-v, m)
            * unit_product(v, k)**2 * pow(unit_product(2*v, k), -1, m)) % m


def regulator():
    pts = P, S, add(P, S), add(P, (S[0], -S[1]))
    data = [value(p, 4) for p in pts]
    assert data == [value(p, 2) for p in pts]
    (l, a), (t, d), (u, f), (v, g) = data
    assert (l+t-u) % M == (l-t-v) % M == (f+g-2*(a+d)) % M == 0
    b = (f-a-d)*pow(2, -1, M) % M
    print("mod 3^31 log(P),log(S),B11,B12,B22 =", l, t, a, b, d)
    strict = (a*t*t - 2*b*l*t + d*l*l) % M
    assert [i % 81 for i in (l, t, a, b, d)] == [54, 33, 45, 27, 36]
    assert strict % 243 == 162
    print("B((t,-l),(t,-l)) mod 3^31 =", strict)
    V = (a*d-b*b) % M
    W = (-strict) % M
    print("raw regulator omega,eta mod 3^31 =", V, W)
    assert V % 9 == W % 27 == 0 and strict
    m = 3**k
    c = frobenius(13)
    assert c == frobenius(14)
    print("Fomega / (3 eta) mod 3^27 =", c)
    x = V//9
    y = W//27*pow(c, -1, m) % m
    scale = pow(log3(Q(4), L)//3, -2, m)
    R = [(2*x+6*y)*scale % m, (2*x-2*y)*scale % m]
    print("signed regulator mod 3^27 =", R)
    assert [r % 729 for r in R] == [234, 69]
    wrong = [(2*x-6*y)*scale % m, (2*x+2*y)*scale % m]
    print("relative-sign control mod 729 =", [r % 729 for r in wrong])
    assert (207*wrong[1]-276*wrong[0]) % 81 == 54
    return R


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    regulator()
