"""Check index-only weights, predictions and the 3,9,27 laws against direct ghosts."""
import argparse
from fractions import Fraction
from math import comb
from pathlib import Path

from nonlinear_audit import add, expansion, scale, shift
from signed_audit import below, discrepancy, read, run
from unit_free import (digits, early_residual, from_digits, multiply, pascal,
                       short_step, tree_weights)


def forest_seed():
    """Group trees by root cost for the first seed, before taking any residues."""
    def d(l, t, sign):
        p = 3**l
        return sign**(t+1)*(Fraction(comb(3*p, t), 3*p) - Fraction(comb(p, t), p))

    sums = {}
    for n in range(1, 6):
        row = {i: d(n-1, i, 1)-d(n-1, i, -1) for i in range(2, 54, 2)}
        for r in range(1, n):
            child = sums[r]
            power = child
            for arity in range(2, 27):
                terms = {}
                for a, c in power.items():
                    for b, f in child.items():
                        if a+b < 54:
                            terms[a+b] = terms.get(a+b, 0)+c*f
                power = terms
                if not power:
                    break
                weight = -d(n-r-1, arity, -1)
                for h, value in power.items():
                    row[h] += weight*value
        assert all(c.denominator == 1 for c in row.values())
        sums[n] = {i: int(c) for i, c in row.items() if c}
    assert tree_weights(0) == [(-sums[5].get(2*i, 0)) % 3 for i in range(27)]
    print('Rational tree sums integral and matched grouped seed through degree 53')


def first(poly):
    return (min(poly), poly[min(poly)]) if poly else None


def check(driver, through, cache):
    def rows(key, w, cap):
        if cache is None:
            return read(run(driver, w, cap), cap)
        lines = (cache / key).read_bytes().splitlines()
        assert len(lines) > cap//2
        return read(b'\n'.join(lines[:cap//2+1]), cap)

    previous = None
    for k in range(2, through+1, 3):
        j, q = (k-2)//3, 3**k
        e, b = 3**(j+2), 3*9**j
        prefix = '1'*(2*k)
        # Need H through 12*q_previous, plus U_next below 15*q_previous.
        cap = 5*q if k < through else max(15*(q//27), 5*b+1)
        u = discrepancy(rows(f'u{k}', prefix+'2', 9*q+cap-1), k)
        xrows = rows(f'x{k}', prefix, 3*q+(cap+2)//3-1)
        unit = {2*i-2*q: (48-r[0]) % 3 for i, r in enumerate(xrows) if i and r[0] != 48}
        assert below(unit, q) == pascal(j, q)
        tail = {i-q: c for i, c in unit.items() if i >= q}
        h = below(add(shift(tail, 3), scale(u, -1)), cap)
        assert first(u) == (e, 1) and below(h, 5*b+1) == early_residual(j)
        print(f'k={k}: baseline={9*q}, U={first(u)}, H={first(h)}')

        if previous is not None:
            oldj, p, a, b0, prev_u, prev_h = previous
            stop = 15*p
            observed = below(u, stop)
            # The prediction receives no x, no h and no next-word coefficients.
            model = from_digits(digits(oldj+1), prev_u)
            assert model == observed
            simple = short_step(oldj, prev_u)
            miss = first(add(observed, scale(simple, -1)))
            assert miss == (6*p+6*a+b0, 1 if oldj else 2)
            improved = short_step(oldj, prev_u, early_residual(oldj))
            miss2 = first(add(observed, scale(improved, -1)))
            assert miss2 is None or miss2[0] > 6*p+6*a+5*b0
            print(f'  {k-3}->{k}: elementary error={miss}, with three terms={miss2}, '
                  f'index weights matched {stop} shifts ({len(observed)} nonzeros)')
            defect = below(add(h, scale(shift(prev_h, 9), -1),
                               scale(shift(prev_h, 27), -1)), 12*p)
            expected = scale(shift(multiply(3*p, shift(prev_u, 9), shift(prev_u, 9)),
                                   offset=9*p), -1)
            assert defect == expected
            print(f'  H transport below {12*p}: first uncorrected error={first(defect)}, '
                  'corrected errors=0')
        previous = (j, q, e, b, u, h)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('driver')
    ap.add_argument('--through', type=int, choices=(5, 8, 11), default=11)
    ap.add_argument('--cache', type=Path, help='Optional directory of raw xK and uK rows')
    args = ap.parse_args()
    expansion()
    forest_seed()
    check(args.driver, args.through, args.cache)
