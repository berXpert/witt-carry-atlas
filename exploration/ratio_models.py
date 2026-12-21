"""Check the cubed polynomial model independently of the fine numerator.

Run after ratio_seventeen.py. The CSV is experimental input only. For each
exhausted window, recover both genuine coordinate prefixes via fast_suffix,
construct the unit part of h^8/a^15, and compare directly with the two model
coordinates from FineTransport17. No polynomial roots are computed.
"""
import csv
from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path

from entry_sources import prod, pw, mix
from signed_cancellation import rows, lead, require


def quotient(num, den):
    """Triangular division of unit series modulo X^len(num) in F3."""
    require(len(num) == len(den) and den[0] != 0)
    out = []
    for j, c in enumerate(num):
        # Nonzero trits are their own inverses.
        out.append((c - sum(u*v for u, v in zip(den[j:0:-1], out))) * den[0] % 3)
    require(prod(out, den, len(num)) == num)
    return out


def verify(exe, row):
    word = row['word']
    d = int(row['d'])
    k = d // 9
    require(9*k == d and int(row['q']) == 0)
    p, s = int(row['p']), int(row['s'])
    require(p or s)
    n = 15*k
    a, h = rows(exe, word, 9*k, 17*k, n)
    r, _ = lead(mix(pw(h, 9, n), pw(a, 17, n), 0, -1))
    require(3*r >= 7*k and Fraction(r, d) == Fraction(row['lambda']))
    t = quotient(pw(h, 8, n), pw(a, 15, n))
    x = mix(pw(t, 27, n), pw(t, 34, n), 7*k, p)
    x = mix(x, pw(t, 36, n), 9*k, s)
    require(pw(a, 3, n)[:12*k] == x[:12*k], word)
    require(pw(h, 3, n) == pw(t, 51, n), word)
    print(word, 'scale', k, 'p,s', p, s, 'excess', r)


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('ghost', type=Path)
    cli.add_argument('--csv', type=Path, default=Path(__file__).with_name('ratio_seventeen.csv'))
    args = cli.parse_args()
    with args.csv.open(newline='') as f:
        data = list(csv.DictReader(f))
    require(len(data) == len({row['word'] for row in data}))
    low = nontriadic = exhausted = 0
    for row in data:
        require(row['fine'] is not None, 'missing fine field', row['word'])
        if row['p'] == '':
            require(Fraction(row['lambda']) < Fraction(7, 27))
            low += 1
        elif row['fine']:
            bound = Fraction(row['fine'])
            require(0 < bound < Fraction(4, 9))
            m = bound.denominator
            while m % 3 == 0:
                m //= 3
            require(m > 1)
            nontriadic += 1
        else:
            verify(args.ghost.resolve(), row)
            exhausted += 1
    print('low, high nontriadic, exhausted', low, nontriadic, exhausted)


if __name__ == '__main__':
    main()
