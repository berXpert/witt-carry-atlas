"""Floating cross-check for E34. No modular symbol tables or CAS required."""
from math import cos, exp, fsum, isqrt, pi, sqrt
from array import array
import argparse
import json
from pathlib import Path

N = 136**2


def period():
    # Real component, pi / AGM(sqrt(e1-e3),sqrt(e1-e2)).
    a, b = sqrt(68), sqrt(34)
    for _ in range(7):
        a, b = (a+b)/2, sqrt(a*b)
    return pi/a


def fourier(limit):
    # Level 32 CM theta series, twisted by (136/k) = (2/k)(k/17) at odd k.
    coeff = array('i', [0]) * (limit+1)
    for x in range(1, isqrt(limit)+1, 2):
        v = x if x % 4 == 1 else -x
        coeff[x*x] += v
        for y in range(2, isqrt(limit-x*x)+1, 2):
            v = -v
            coeff[x*x+y*y] += 2*v
    symbol = [((1 if k % 8 in (1, 7) else -1)
               * {0: 0, 1: 1, 16: -1}[pow(k, 8, 17)]) for k in range(136)]
    for k in range(1, limit+1, 2):
        coeff[k] *= symbol[k % 136]
    return coeff


def symbols(n, coeff):
    m = 3**(n+1)
    h = 2*pi/(136*m)
    cutoff = 1000*m
    sums = [0.0]*m
    for k in range(1, cutoff+1, 2):
        if coeff[k]:
            sums[k % m] += coeff[k] * exp(-h*k) / k
    wave = [cos(2*pi*i/m) for i in range(m)]
    def sample(a):
        return fsum(sums[i] * wave[a*i % m] for i in range(m))
    # Fricke sign -1. Only the real parts are needed.
    coprime = {a: sample(a) for a in range(1, m//2+1) if a % 3}
    result = []
    for j in range(3**n):
        a = pow(4, j, m)
        b = pow(N*a, -1, m)
        v = (coprime[min(a,m-a)] + coprime[min(b,m-b)]) / period()
        result.append(2*v)
    return result


def extract(n, row):
    """Direct expansion at Y=1, skipping polynomial remainder reduction."""
    m = 3**((n+1)//2)
    size = 3**(n//2)
    first = sum(j*x for j, x in enumerate(row))
    second = sum(j*(j-1)//2*x for j, x in enumerate(row))
    shift = sum(3**(i-1) for i in range(n-1, 0, -2))
    sign = (-1)**(n//2 + 1)
    q, remainder = divmod(sign*(second-shift*first), size)
    if sum(row) or first % (m*size) or remainder:
        raise ValueError(f"failed lower terms or division at {n}")
    return first, second, q, m, q % m


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--last", type=int, default=8, choices=range(1, 9))
    parser.add_argument("--compare", type=Path, help="compare after computing all rows")
    args = parser.parse_args()
    coeff = fourier(1000*3**(args.last+1))
    rows = {}
    print("n conductor count first second signed_quadratic modulus residue")
    for n in range(1, args.last+1):
        real = symbols(n, coeff)
        row = [round(v) for v in real]
        if max(abs(v-x) for v, x in zip(real, row)) >= 1e-8:
            raise ValueError(f"no near-integer at level {n}")
        rows[str(n)] = row
        print(n, 3**(n+1), len(row), *extract(n, row), flush=True)
    if args.compare:
        expected = json.loads(args.compare.read_text())
        for n, row in rows.items():
            if row != expected[n]:
                raise ValueError(f"theta mismatch at level {n}")
        print(sum(map(len, rows.values())), "rounded entries agree with exact tables")


if __name__ == "__main__":
    main()
