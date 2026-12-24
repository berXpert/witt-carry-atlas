"""Transfer two old real modular symbols to level 37*1297*N modulo three."""
from pathlib import Path
import sys

base = Path(__file__).resolve().parent
sys.path.insert(0, str(base.parent / "atlas"))
from audit import kernel, path, solve
from symbols import moment


def order(row):
    return next(i for i in range(len(row)) if moment(row, i) % 3)


def transfer(d, table, n):
    delta, weights = kernel(d)
    m = 3**n
    b = 3*m
    row = [sum(w * sum(table[i] for i in path(a*delta+u*b, b*delta))
               for u, w in weights)
           for a in (pow(4, i, b) for i in range(m))]
    opposite = sum(2 * 3**(k-1) for k in range(n-1, 0, -2))
    assert order(row) == opposite
    print(d, n, "old order", opposite, end="")
    for prime, extra in ((37, 3), (1297, 27)):
        shift, = [i for i in range(m) if pow(4, i, b) == prime % b]
        assert shift % extra == 0 and shift % (3*extra) != 0
        row = [row[j] - row[(j+shift) % m] for j in range(m)]
        print(" shift", shift, "order", order(row), end="")
    j = order(row)
    assert j == opposite + 30 < m-1
    # Unknown constant in comparing relative paths contributes only at m-1.
    assert order([v+1 for v in row]) == order([v+2 for v in row]) == j
    print(" signed degree", j-opposite)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    table = solve()
    # E1 at the head of the unrestricted-rank construction.
    for n in range(6):
        b = 3**(n+1)
        row = [sum(table[j] for j in path(pow(4, i, b), b))
               for i in range(3**n)]
        assert sum(row) == -(-3)**(n//2)
        assert order(row) == sum(2 * 3**(k-1) for k in range(n-1, 0, -2))
    for d in (91, 97):
        for n in (4, 5):
            transfer(d, table, n)
