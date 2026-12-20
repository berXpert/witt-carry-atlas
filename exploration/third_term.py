"""Exact scalar checks for selected summands of the telescoped digit expansion."""
from argparse import ArgumentParser
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import subprocess

from power_overlap import representative, responses
from tripling import binomials

TOP = 22  # in T = t^(M/9)


@lru_cache(None)
def terms(j, b, unit, d):
    """List the signed discrepancy through degree TOP/d in rescaled units."""
    scale = 3**(j+3)
    rows = [binomials(3**r, 3*scale) for r in range(j, j+4)]
    out = {}
    for i in range(1, TOP*unit//d+1):
        z = 3*next(rows[2])-next(rows[3])
        if i % 3 == 0:
            z += 9*next(rows[1])-27*next(rows[0])
        c = representative(z if i % 2 else b*z, scale)
        if c:
            e, rem = divmod(i, unit)
            assert rem == 0 and e % c.denominator == 0, (j, i, c)
            out[e] = c
    return out


def mul(a, b):
    return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(TOP+1)]


def summand(w, position, j, k):
    """-Delta_j at a digit position, expressed in the common variable T."""
    n = 2*k-2
    assert len(w) <= n and j+2 <= n-position and (n-position-j) % 2 == 0
    b = int(('1'+w)[position])
    assert b in (1, 2)
    if position:
        row = list(responses(w[:position-1], TOP))[position-1]
        arg = [-1 if a == 2 else a for a in row]
    else:
        arg = [0, 1] + [0]*(TOP-1)
    d = next(i for i, a in enumerate(arg) if a)
    # Scalar exponent i contributes arg(T)^(i/unit).
    unit = 3**((position+j)//2)
    coeff = terms(j, 1 if b == 1 else -1, unit, d)
    value = [Fraction(0)]*(TOP+1)
    power = [1]+[0]*TOP
    for e in range(1, max(coeff, default=0)+1):
        power = mul(power, arg)
        if e in coeff:
            value = [v+coeff[e]*a for v, a in zip(value, power)]
    return value


def check(w, k, steps):
    total = [Fraction(0)]*(TOP+1)
    for i, j, degree, sign in steps:
        term = summand(w, i, j, k)
        total = [a+b for a, b in zip(total, term)]
        reduced = [representative(a.numerator, a.denominator) for a in total]
        lead = next((r, c) for r, c in enumerate(reduced) if c)
        assert lead == (degree, sign), (w, i, j, lead)
        print(w, k, i, j, *lead)


def examples(exe):
    cases = {'110000000000': (5, 0), '110000000001': (10, 2), '110000000022': (25, 1)}
    for word, (d, c) in cases.items():
        row = subprocess.check_output([exe], input=f'{word} 4374 1\n', text=True).strip()
        assert len(row) == 4375 and int(row[4374]) == c
        assert next(i for i, a in enumerate(row) if a != '0') == d
        print(word, d, c)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--fast-suffix', type=Path)
    args = parser.parse_args()
    print('prefix k digit-index delta-index first-T-degree coefficient')
    first = [(0, 2, 9, 1), (1, 5, 18, 1), (2, 8, 20, 1)]
    for w in ('11', '12'):
        check(w, 7, first)
    extra = [(7, 11, 21, 1), (1, 7, 22, 1), (0, 4, 21, 1)]
    for w in ('1100121', '1100122'):
        check(w, 11, first+extra)
    if args.fast_suffix:
        examples(args.fast_suffix.resolve())
    for w in ('1100211', '1100212'):
        check(w, 11, first+[(7, 11, 20, -1)])
