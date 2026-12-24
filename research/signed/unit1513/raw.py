"""Compute the raw Bernardi determinant with no signed or Frobenius inputs."""
from fractions import Fraction as Q
from math import comb, gcd, isqrt
from pathlib import Path
from sys import path

path.insert(0, str(Path(__file__).resolve().parents[1]))
from factor1513.height import P, S, U, V, add, d, log3, residue
from projected import K


def height(A, T, multiple, L):
    x, y = T
    assert y*y == x**3+A*x and multiple in (4, 8)
    for _ in range(multiple.bit_length()-1):
        x, y = add(A, (x,y), (x,y))
    e = isqrt(x.denominator)
    assert e**2 == x.denominator and e**3 == y.denominator and e % 3 == 0
    assert gcd(gcd(3*x.numerator**2+A*e**4, 2*y.numerator), 2*d) == 1
    t = -x/y
    z = Q(residue(t, 3**(2*L)))
    assert z % 3 == 0
    terms = (L+1)//2
    w = [comb(2*i, i)*A**i for i in range(terms+1)]
    h = [1]+[Q(-w[i], 2*(4*i-1)) for i in range(1, terms+1)]
    corr = sum(z**(4*i)/(4*i)*sum(h[j]*w[i-j] for j in range(i+1))
               for i in range(1, terms+1))
    return residue(Q(2, multiple**2)*(log3(e/t, L)-corr), 3**L)


def determinant(A, p, q):
    pts = (p, q, add(A,p,q), add(A,p,(q[0],-q[1])))
    L = K+4
    m = 3**L
    rows = [height(A,T,4,L) for T in pts]
    assert rows == [height(A,T,8,L) for T in pts]
    a, c, plus, minus = rows
    assert (plus+minus-2*a-2*c) % m == 0
    b = (plus-minus)*pow(4,-1,m) % m
    return (a*c-b*b) % m


def raw():
    Y = determinant(-d*d,P,S)
    assert Y == determinant(4*d*d,U,V)
    assert Y % 9 == 0 and Y % 27
    return Y//9 % (3**K)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    print("Y/9 mod 3^%d =" % K, raw())
