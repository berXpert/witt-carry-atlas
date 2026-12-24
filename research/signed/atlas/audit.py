"""Independent continued-fraction, moment and first-unit checks for Chapter 14.1."""

from collections import Counter
from csv import reader
from math import gcd, isqrt
from pathlib import Path
import sys

base = Path(__file__).resolve().parent
sys.path.insert(0, str(base.parents[1] / "cyclotomic" / "vela"))
from symbols import moment, path, solve

FOCUS = (299, 154, 257)
DELAYED = (323, 674, 866)
MATCHED = (674, 793, 257)


def kernel(d):
    """For squarefree d, return positive fundamental modulus and twist weights."""
    assert d > 1 and all(d % (j*j) for j in range(2, isqrt(d) + 1))
    delta = d if d % 4 == 1 else 4*d
    odd = d if d % 2 else d // 2
    primes = [q for q in range(3, odd + 1, 2)
              if odd % q == 0 and all(q % j for j in range(2, isqrt(q) + 1))]
    weights = []
    for u in range(1, delta):
        if gcd(u, delta) != 1:
            continue
        s = -1 if odd % 4 == u % 4 == 3 else 1
        if d % 2 == 0 and u % 8 in (3, 5):
            s = -s
        for q in primes:
            if pow(u, (q - 1) // 2, q) != 1:
                s = -s
        weights.append((u, s))
    assert sum(s for _, s in weights) == 0
    return delta, weights


def sample(d, table, n, expected):
    delta, weights = kernel(d)
    b = 3**(n+1)
    # The Manin symbols in 'table' have central value one instead of 1/4.
    # Keep the factor below in denominators through the raw moments.
    denom = 2 if delta == d else 4
    row = [
        sum(sign * sum(table[j] for j in path(a*delta + b*u, b*delta))
            for u, sign in weights)
        for a in (pow(4, j, b) for j in range(3**n))
    ]
    assert sum(row) == 0

    # The opposite-parity product B reduces to T^(2c) modulo three.
    # Its logarithmic derivative at Y=1 is c.
    c = sum(3**(i - 1) for i in range(n - 1, 0, -2))
    eps = (-1)**(n//2 + 1)
    power = 3**((n+1)//2)
    numerator, rem = divmod(eps*(moment(row, 2) - c*moment(row, 1)), 3**(n//2))
    assert rem == 0
    quadratic = numerator * pow(denom, -1, power) % power
    sign = 0 if n % 2 else 1
    assert quadratic == expected[sign+4] % power

    # Read the low-layer first unit directly, including all skipped positions.
    if n in (3, 4):
        k = next(j for j in range(3**n) if moment(row, j) % 3)
        first = eps * moment(row, k) * pow(denom, -1, 3) % 3
        assert k - 2*c == expected[sign] and first == expected[sign+2]
    return quadratic


def central_checks(table):
    records = (base / "selection.txt").read_text().splitlines()
    count = 0
    for line in records:
        if line.startswith("# unresolved "):
            d, central = map(int, (line.split()[2], line.split()[-1]))
            delta, weights = kernel(d)
            raw = sum(s * sum(table[j] for j in path(u, delta)) for u, s in weights)
            assert raw == central * (4 if delta == d else 8) != 0
            count += 1
    assert count == 15
    print("Nonzero central values verified for all 15 ambiguous intervals.")


def main():
    with (base / "atlas.csv").open() as f:
        csv = reader(f)
        assert len(next(csv)) == 7
        curves = [tuple(map(int, row)) for row in csv]
    data = {d: row for d, *row in curves}
    assert len(data) == len(curves) == 38
    assert list(data) == sorted(data)
    assert all(d < 1001 and d % 3 and len(row) == 6 for d, row in data.items())
    pairs = Counter(tuple(v[:2]) for v in data.values())
    print("signed degree counts", sorted(pairs.items()))
    assert tuple(d for d, v in data.items() if min(v[:2]) > 2) == DELAYED
    assert [data[d][0] for d in FOCUS] == [4, 6, 8]
    assert all(data[d][4] % 3 == 0 and data[d][4] % 9 != 0 for d in FOCUS)
    assert data[34][4:] == [47 % 27, 69 % 27]
    assert [data[d][0] for d in MATCHED] == [4, 6, 8]
    assert all(data[d][4] == 3 for d in MATCHED)
    table = solve()
    central_checks(table)
    for d, row in data.items():
        for n in (3, 4):
            sample(d, table, n, row)
    print("Layers 3 and 4 verified on all 38 twists.")
    for d in dict.fromkeys(FOCUS + DELAYED + MATCHED):
        a, b = (sample(d, table, n, data[d]) for n in (5, 6))
        print("layers 5 and 6", d, "quadratic mod 27", a, b)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    main()
