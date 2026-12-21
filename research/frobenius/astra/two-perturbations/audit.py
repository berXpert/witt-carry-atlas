"""Check signed initial terms against unmodified centered integer ghosts."""
import argparse
from collections import Counter
from subprocess import check_output

from classify import cases, predict, single

TARGETS = [(8,1,2), (8,2,8), (9,2,4), (9,4,10),
           (10,10,12), (10,2,6), (11,2,8), (11,1,2)]


def pairs(limit):
    for k in range(1, limit+1):
        for w, i, j, digits in cases(k):
            yield w, 6*3**k, (k, i, j, digits)


def singles(limit):
    for k in range(1, limit+1):
        for i in range(1, 2*k+1):
            for d in '02':
                yield '1'*(i-1)+d+'1'*(2*k-i)+'2', 6*3**k, (k, i, d)


def targets():
    for k, i, j in TARGETS:
        yield '1'*(i-1)+'2'+'1'*(j-i-1)+'0'+'1'*(2*k-j)+'2', 6*3**k, (k, i, j, '20')


def audit(driver, jobs, detailed=False):
    jobs = list(jobs)
    rows = check_output([driver], input=''.join(f'{w} {cap}\n' for w, cap, _ in jobs),
                        text=True).splitlines()
    compare(jobs, rows, detailed)


def compare(jobs, rows, detailed=False):
    assert len(rows) == len(jobs)
    counts = Counter()
    different = 0
    for (w, cap, args), line in zip(jobs, rows):
        word, cutoff, a, b, r = line.split()
        assert word == w and int(cutoff) == cap
        term = single(*args) if len(args) == 3 else predict(*args)
        n, c = term
        assert n <= cap and c in (-1, 1)
        assert r == str(n)+('+' if c == 1 else '-'), (w, args, r, term)
        different += (b != r)
        counts[args[-1]] += 1
        if detailed:
            print(*args, f'cap={cap}', f'A={a}', f'B={b}', f'R={r}')
    print('Verified', len(rows), 'cases', dict(counts), 'B and R differ in', different)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('driver')
    ap.add_argument('--limit', type=int, default=7, choices=range(1, 12))
    ap.add_argument('--targets', action='store_true')
    args = ap.parse_args()
    print('All positions through k =', args.limit)
    audit(args.driver, singles(args.limit))
    audit(args.driver, pairs(args.limit))
    if args.targets:
        print('Targeted double zeros, k i j substitutions and signed orders')
        audit(args.driver, targets(), True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    main()
