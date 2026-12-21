"""Independent checks for the binary branch law and small-order populations."""
from collections import Counter
from csv import DictReader
from pathlib import Path

from binarycheck import witt


def check():
    # Read the original full-vector counts without changing any archived data.
    recorded = {}
    with Path(__file__).with_name('binary-witt-families.csv').open() as source:
        for row in DictReader(source):
            length, order, count, *comparison = row.values()
            n = int(length) - 2
            k = 0 if order == 'silent' else int(order)
            key = (n, k)
            assert key not in recorded
            recorded[key] = (int(count), *(int(x or 0) for x in comparison))

    for n in range(19):
        counts = {k: row for (m, k), row in recorded.items() if m == n}
        assert sum(c[0] for c in counts.values()) == 2**(n+2)
        assert counts[0][0] == 2**(n+1)
        assert counts[1][0] == 2
        assert counts.get(2, (0,))[0] == 4*max(n-1, 0)
        assert counts.get(3, (0,))[0] == 2*(n == 1)
        assert sum(c[2]-c[3] for c in counts.values()) == 0
        if n:
            assert all(sum(c[1:]) == c[0] for k, c in counts.items() if k)
    print('Archived counts agree through length 20')

    # Integer-packed ghosts. The low bit is the earliest interior digit.
    previous = None
    total = 0
    for index, current in enumerate(witt(2, 12, 96)):
        if index == 0:
            continue
        n = index-1
        assert len(current) == 2**n
        total += len(current)
        bins = Counter()
        for bits, terms in enumerate(current):
            assert terms, (n, bits, 'unresolved at degree 96')
            d = min(terms)
            assert (d == 1) == (bits == 0)
            assert (d == 3) == (n == 1 and bits == 1)
            # The only unit positions allowed for order two are the
            # first one and its immediate successor, which must exist.
            first = (bits & -bits).bit_length()-1
            quadratic = 0 <= first < n-1 and bits < 2**(first+2)
            assert (d == 2) == quadratic
            assert (3 in terms) == (bits == 0 and n > 0 or d == 3 or
                                    quadratic and bits != 1)
            bins[d, 0] += 2
            if n:
                parent = previous[bits % len(previous)]
                dp = min(parent)
                bins[d, 1 if d < dp else 2 if d == dp else 3] += 2
        if n:
            for i, parent in enumerate(previous):
                left, right = current[i], current[i+len(previous)]
                assert left.keys() ^ right.keys() == parent.keys()
                a, b, c = min(left), min(right), min(parent)
                assert a == b < c or min(a, b) == c < max(a, b)
        actual = {k: tuple(bins[k, i] for i in range(4)) for k, _ in bins}
        assert actual == {k: v for (m, k), v in recorded.items() if m == n and k}
        previous = current
    print(f'Packed ghost checks passed through length 12 on {total} active interiors')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    check()
