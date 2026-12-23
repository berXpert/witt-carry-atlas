"""Finite odd-layer tests on E34. Arithmetic first, then reciprocal symbol data."""
import argparse
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE))
from heights.bernardi import P_POINT, Q_POINT, add
from unit.check import arithmetic, analytic
from vela.symbols import solve, theta, moment


def unit_coordinate(U):
    """Return log_E(U)/(-3/2) modulo 3^7 via m=54, with no height input."""
    V = add(U, U)
    for _ in range(3):
        V = add(add(V,V), V)
    t = -V[0] / V[1]
    q = -t / 81
    assert q.denominator % 3
    return q.numerator * pow(q.denominator, -1, 3**7) % 3**7


def honda_test():
    """Check the coefficients through T^90 in the Honda functional equation."""
    # Coefficients of (1+X)^(9^i)-1 times (-1/3)^i.
    # For i >= 13 the bound i-floor(log_3 90) >= 9 suffices.
    for j in range(1,91):
        def f(k):
            return sum(Q((-1)**i*comb(9**i,k),3**i) for i in range(13))
        h = f(j) + (f(j//9)/3 if j % 9 == 0 else 0)
        assert h.denominator % 3
        if j == 1:
            assert (4*h-1).numerator % 3**8 == 0
    # Log d_n = (-1)^m sum_i (-1/3)^i pi_{n-2i} + constant_n.
    # Tr_{n/n-1} kills pi_n and triples every lower term.
    const = lambda m: Q(-1,2*3**m)
    assert 3*const(0) == Q(-3,2)
    for m in range(1,7):
        assert 3*const(m) == const(m-1)
        for i in range(1,m+1):
            assert 3*(-1)**m*Q(-1,3)**i == (-1)**(m-1)*Q(-1,3)**(i-1)


def lift_test(k):
    N = 3**(2*k-1)
    b = lambda i: (i % N)*((i % N)-1)//2
    # Interior second differences equal 1. Check the two wrap positions too.
    for i in range(N):
        assert (b(i+2)-2*b(i+1)+b(i)-1) % N == 0
    assert (b(0)-2*b(N-1)+b(N-2)-1) % (3*N) != 0


def reciprocal(k, table):
    n = 2*k-1
    if k <= 4:
        row = theta(table, n)
        assert all(v.denominator == 1 for v in row)
        F = [(-1)**(k-1) * int(v) for v in row]
        assert sum(F) == 0 and moment(F, 1) % 3**n == 0
        v, rem = divmod(moment(F,2), 3**(k-1))
        assert not rem
        return v % 3**k
    # New run of the independently developed 13.9 C++ symbol method.
    return -analytic()[0] % 3**k


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("assertions required")
    honda_test()
    r, s, t = [unit_coordinate(U) for U in (P_POINT, Q_POINT, add(P_POINT,Q_POINT))]
    assert r % 3 and s % 3 and (r+s-t) % 3**7 == 0
    R, _ = arithmetic()
    print("r(P), r(Q), r(P+Q) mod 2187",r,s,t)
    print("prediction from points mod 2187", *[(-2*R*w)%3**7 for w in (r,s,t)])
    table = solve()
    top = 7 if args.full else 4
    for k in range(1,top+1):
        lift_test(k)
    H = reciprocal(top,table) if args.full else None
    print("k n h2 C(P) C(Q) C(P+Q) zero-on-strict")
    for k in range(1,top+1):
        m = 3**k
        h = reciprocal(k,table) if k <= 4 else H % m
        if H is not None:
            assert h == H % m
        values = [(w*h)%m for w in (r,s,t)]
        assert values == [(-2*R*w)%m for w in (r,s,t)]
        test = (s*values[0]-r*values[1])%m
        assert test == 0 and (values[0]+values[1]-values[2])%m == 0
        print(k,2*k-1,h,*values,test)


if __name__ == "__main__":
    main()
