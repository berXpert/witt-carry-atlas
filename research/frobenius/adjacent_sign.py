"""Independent tests of the adjacent 20 return using the centered ghost driver."""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations
from subprocess import check_output

from signed_audit import read, run
from unit_free import digits, multiply, scale, add, shift


def pascal(b, m):
    """Compute (1-z)^(b+1) by ternary digits, then relabel the coefficients."""
    row = {0: 1}
    for i, digit in enumerate(digits(b+1)):
        for _ in range(digit):
            row = add(row, scale(shift(row, offset=3**i), -1))
    return {3*m-3*m//3**r: c for r, c in row.items()}


def prediction(v, b, m, stop, sign, weighted):
    # Positive ninth power, unless running the negative control.
    if weighted:
        chi = shift(pascal(b, m), 3)
        first = multiply(stop, chi, chi, shift(v, 3))
    else:
        first = shift(v, 3)
    result = add(first, scale(shift(v, 9), sign), shift(v, 27))
    return {i: c for i, c in result.items() if i < stop}


def errors(v, model, stop):
    keys = sorted(v.keys() | model.keys())
    return [(i, (v.get(i, 0)-model.get(i, 0)) % 3) for i in keys
            if i < stop and v.get(i, 0) != model.get(i, 0)]


def signed(driver, through):
    for b in range(through+1):
        m = 2*27**b
        w = '20'+'1'*(2+6*b)+'2'
        # Output needs shifts below 9*M_old. Input needs shifts below 3*M.
        cap = 15*m+(3*m if b < through else 9*(m//27))-1
        rows = read(run(driver, w, cap), cap)
        v = {2*i-15*m: r[2]-48 for i, r in enumerate(rows) if r[2] != 48}
        e = 4*3**b if b else 0
        assert min(v) == e and v[e] == 2
        # Independent unit check. Its measured coefficients never enter prediction.
        cols = read(run(driver, w[:-1]+'1', 9*m-1), 9*m-1)
        actual = {2*i-6*m: (48-r[0]) % 3 for i, r in enumerate(cols) if r[0] != 48}
        assert actual == pascal(b, m)
        print(f'b={b} M={m} ord(R)={15*m+e} sign=- unit={sorted(actual.items())}')
        if b:
            a, p = b-1, m//27
            stop = 9*p
            plain = prediction(prev, a, p, stop, 1, False)
            model = prediction(prev, a, p, stop, 1, True)
            negative = prediction(prev, a, p, stop, -1, False)
            wrong = errors(v, negative, 6*p)
            diff = errors(v, plain, stop)
            if a == 0:
                assert not errors(v, model, stop) and diff[0] == (12, 2)
                print('  seed: plain error at 12, digit-weighted matched 18 shifts')
            else:
                n = 1
                while (a+1) % (3*n) == 0:
                    n *= 3
                predicted_first = 9*p-9*p//3**n+12*3**a
                assert diff[0] == (predicted_first, (-((a+1)//n)) % 3)
                assert diff[0][0] >= 6*p and not errors(v, model, stop)
                assert wrong[0] == (36*3**a, 1)
                print(f'  negative control below {6*p}: {len(wrong)} errors, first {wrong[0]}')
                print(f'  positive unweighted first error {diff[0]}, digit-weighted matched {stop} shifts')
        prev = v


def three_zeros(driver):
    # Separate finite pilot. Three zero constants force the ordered changes 200.
    for k in range(2, 7):
        q = 3**k
        sample = []
        for i, j, l in combinations(range(2*k), 3):
            word = list('1'*(2*k)+'2')
            word[i], word[j], word[l] = '2', '0', '0'
            sample.append(''.join(word))
        lines = check_output([driver], input=''.join(f'{w} {10*q}\n' for w in sample),
                             text=True).splitlines()
        assert len(lines) == len(sample)
        counts = Counter()
        for w, line in zip(sample, lines):
            name, cap, first, second, disc = line.split()
            assert name == w and int(cap) == 10*q and disc[-1] in '+-'
            counts[Fraction(int(disc[:-1]), q)] += 1
            if w == '1112101110112':
                assert (first, second, disc) == ('1296-', '3888-', '4050-')
                print(' ', line)
        print(f'k={k} triple cases={len(sample)} min={min(counts)} max={max(counts)}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('driver')
    ap.add_argument('--through', type=int, choices=[2, 3], default=3)
    ap.add_argument('--pilot', help='Optional path to the batch driver from astra/direct.cpp')
    args = ap.parse_args()
    signed(args.driver, args.through)
    if args.pilot:
        three_zeros(args.pilot)
