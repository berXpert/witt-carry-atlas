"""Cross-check the 05.3 run prediction, including the sign at weight W."""
from argparse import ArgumentParser
from collections import Counter
from itertools import product
from pathlib import Path
from subprocess import PIPE, Popen
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'ternary' / 'pairs'))
from ghost import responses


def prediction(word):
    weight, coeff = 1, -1
    for run in word.split('0'):
        if not run:
            continue
        n = len(run)
        if n % 2:
            factor = 2 * 3**(n//2)
            multiplier = -int(run[0])
        else:
            factor = 4 * 3**(n//2-1)
            multiplier = int(run[0]) - sum(map(int, run[1::2]))
        weight *= factor
        coeff = multiplier * coeff**2 % 3
    return weight, coeff % 3


def check(depth, proc=None):
    counts = Counter()
    for n in range(depth+1):
        for letters in product('012', repeat=n):
            w = ''.join(letters)
            weight, expected = prediction(w)
            if proc is None:
                row = next(r for i, r in enumerate(responses(w, weight)) if i == n)
            else:
                print(w or '-', weight, 1, file=proc.stdin, flush=True)
                row = list(map(int, proc.stdout.readline().strip()))
            assert len(row) == weight+1 and not any(row[:weight]), (w, weight)
            assert row[weight] == expected, (w, weight, expected, row[weight])
            counts[expected] += 1
    print('Words', sum(counts.values()), 'zero', counts[0], '+1', counts[1], '-1', counts[2])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--depth', type=int, default=6)
    parser.add_argument('--fast', help='Path to the compiled fast_suffix helper')
    args = parser.parse_args()
    if args.depth < 0:
        parser.error('Depth must be nonnegative')
    if args.fast:
        with Popen([args.fast], stdin=PIPE, stdout=PIPE, text=True) as proc:
            check(args.depth, proc)
    else:
        check(args.depth)
