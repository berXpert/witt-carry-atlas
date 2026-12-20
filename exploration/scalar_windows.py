"""Exact coefficient windows for the two-sign ternary carry recurrence."""
from fractions import Fraction
from math import comb


def f(b, n, k):
    """Coefficient of Z^k in F_(n+1)(b,Z) - F_n(b,Z), for k > 0."""
    def term(i):
        p = 3**i
        return Fraction(comb(p, k)*b**(p-k), p) if k <= p else Fraction(0)
    return term(n+1)-term(n)


def psi(b, n, k):
    return f(b,n,k) - (f(b,n-2,k//3) if k%3 == 0 else 0)


def check(b):
    # Inclusive cutoffs and expected nonzero representatives.
    for n, end, expected in [(4,36,{27:-1}), (5,90,{81:Fraction(-1,3)}),
                             (6,180,{}), (7,243,{243:-1})]:
        for k in range(1, end+1):
            difference = psi(b,n,k)-expected.get(k,0)
            assert difference.denominator == 1 and difference.numerator % 3 == 0, (b,n,k)
        print(f"b={b:+d}, psi_{n} through {end}: {expected}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    for b in (1, -1):
        check(b)
