"""Prediction using only modular integer arithmetic on rational point numerators."""
from fractions import Fraction
from math import isqrt, gcd

A = -34**2


def initial(x):
    x = Fraction(x)
    y = (x*x-A)**2 / (4*x*(x*x+A))
    a, d = isqrt(y.numerator), isqrt(y.denominator)
    assert a*a == y.numerator and d*d == y.denominator
    assert gcd(a, 34) == 1 and d % 9 in (3, 6)
    return a, d


def triple(a, d, mod):
    f = (a**8 - 6*A*a**4*d**4 - 3*A**2*d**8)
    g = (3*a**8 + 6*A*a**4*d**4 - A**2*d**8)
    return a*f % mod, d*g % mod


def ratio(x, t):
    n = 2*t+2
    cutoff = 3**n
    output = 3*cutoff
    mod = cutoff*output
    a, d = initial(x)
    for _ in range(t):
        a, d = triple(a, d, mod)
    assert d % 3**(t+1) == 0 and d % 3**(t+2)
    assert (a*a-1) % 3**(n-1) == 0
    u = pow(a, 6, mod)
    v = pow(4, 6*9**t, mod)
    assert (u-1) % cutoff == (v-1) % cutoff == 0
    return ((u-1)//cutoff * (v+1) * pow((v-1)//cutoff * (u+1), -1, output)) % output


def predict(t):
    mod = 3**(2*t+3)
    a,b,c = [ratio(x, t) for x in (-2, -16, Fraction(2178,49))]
    return (4*a*b - (c-a-b)**2) % mod

def raw(k):
    # Archived second binomial moments only. No signed or height residues.
    from pathlib import Path
    rows = (Path(__file__).resolve().parents[1]/"unit/replay.txt").read_text().splitlines()
    i = next(j for j,row in enumerate(rows) if row.startswith("n conductor"))
    def moment(n):
        data = rows[i+n].split()
        assert int(data[0]) == n and int(data[1]) == 3**(n+1)
        return int(data[3])
    s = moment(2*k-1) + 3*moment(2*k-2)
    value, rem = divmod((-1)**k * s, 3**(k-1))
    assert rem == 0
    return value % 3**k


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    print("t  numerator prediction  correction  corrected mod 3^(2t+3)")
    for t in range(27):
        n = 2*t+2
        pred = predict(t)
        delta = 2*3**n
        corrected = (pred + delta) % 3**(n+1)
        # Check the transition on the arithmetic side and an extra digit.
        assert predict(t+1) % 3**(n+1) == corrected
        if n+1 <= 7:
            assert raw(n+1) == corrected
        if t in (0,1,2,3,12,25,26):
            print(t, pred, delta, corrected)
    print("arithmetic transitions t=0..26, archived moments k=3,5,7 passed")


if __name__ == "__main__":
    main()
