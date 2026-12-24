"""Compare the new outputs and the earlier signed computation, then test the bounds."""
from ast import literal_eval
from fractions import Fraction
from math import factorial, gcd
from pathlib import Path

from projected import K, N
from raw import raw, log3


def main():
    here = Path(__file__).resolve().parent
    prev = here.parent / "factor1513"
    line = (here / "projected.txt").read_text().strip()
    assert line.startswith(f"projected sum mod 3^{K} = ")
    S = int(line.split()[-1])
    assert K == 70 and N == 81
    assert N+1-2*4-2 >= K
    m = 3**K
    assert 0 < S < m and S % 3
    Y9 = raw()
    u = S*pow(64*Y9, -1, m) % m
    print(f"S, Y/9, scalar mod 3^{K} =", [S, Y9, u])

    # Compare each input separately before testing the scalar.
    old = (prev / "comparison.txt").read_text().splitlines()[-1]
    A, R, _, _ = literal_eval(old.split(" = ")[1])
    old_y = (prev / "points.txt").read_text().splitlines()[1]
    assert 9*Y9 % 3**31 == literal_eval(old_y.split(" = ")[1])[0][0]
    log_unit = log3(Fraction(4), 31)//3
    assert (S-8*log_unit**2*(A[0]+3*A[1])) % 3**27 == 0
    assert (8*Y9-log_unit**2*(R[0]+3*R[1])) % 3**27 == 0
    assert u == 16

    # Conditional square gap, and a counterexample just beyond the rational bound.
    assert gcd(2*m-1, factorial(1000)) == 7*23
    assert gcd(2*m+1, factorial(1000)) == 1
    print("first surviving nontrivial odd square =", (2*m+1)**2)
    C = 16*10**88
    b = m*C+1
    assert gcd(m,b) == 1 and Fraction(m,b) < Fraction(1,C)
    assert m*pow(b,-1,3*m) % (3*m) == m
    print("normalized rational denominator cutoff =", b-1)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    main()
