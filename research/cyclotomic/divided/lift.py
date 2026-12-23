"""Replay the combined odd/even test after the independent rational calculation."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import sys

from point import compute

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE))
from vela.symbols import solve, theta


def weighted(row, n):
    N = 3**n
    assert len(row) == N
    weights = [comb(j,2) for j in range(N)]
    assert all((weights[(j+2)%N] - 2*weights[(j+1)%N] + weights[j] - 1) % N == 0
               for j in range(N))
    # Pair the lift with the reciprocal symbols. Account for the Honda sign.
    return F((-1)**(n//2),N)*sum(u*v for u,v in zip(weights,row))


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    log_p, target, predicted = compute(27)
    table = solve()
    rows = {0:theta(table,0)}
    assert rows[0] == [0]
    for n in range(1,8):
        row = rows[n] = theta(table,n)
        assert sum(row) == 0 and all(x.denominator == 1 for x in row)
        if n >= 2:
            d = 3**(n-1)
            assert [sum(row[i::d]) for i in range(d)] == [-v for v in rows[n-2]]*3
    print("k odd even combined(P)")
    for k in range(1,5):
        n,m = 2*k-1,3**k
        odd = weighted(rows[n],n)
        even = weighted(rows[n-1],n-1) if k > 1 else 0
        assert (odd+F(predicted[0],m)).denominator == 1
        assert (even+F(3*predicted[1],m)).denominator == 1
        num = -2*log_p*m*(odd+even)
        assert num.denominator == 1
        combined = num.numerator*pow(4,-1,m) % m
        assert combined == target % m
        print(k,n,n-1 if k>1 else "-",combined)
    # Independent of the fresh, smaller symbol run above.
    data = (BASE / "independent/replay.txt").read_text().splitlines()[0].split()
    assert data[0] == "A"
    plus,minus = map(int,data[1:])
    assert predicted == [plus,minus]
    assert log_p*(plus+3*minus)*pow(2,-1,3**27) % 3**27 == target
    print("archived signed coefficients agree through 27 trits")


if __name__ == "__main__":
    main()
