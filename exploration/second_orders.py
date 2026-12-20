"""Explore the second-order spectrum and the signed two-zero crossing.

Run from the repository root with the compiled fast_suffix program.
Small second labels are read directly from the existing Lean witness.
No finite check is a proof of the infinite-family assertions.
"""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from itertools import product
from pathlib import Path
import re

from two_units import first, ghosts
from overflow08 import require

ROOT = Path(__file__).resolve().parents[1]


def labels():
    data = (ROOT/'lean/WittCarryAtlas/Ternary/Coverage15.lean').read_text()
    rows = re.findall(r'\((\d+), (\d+), \d+, \d+, \d+, \d+\)', data)
    values = sorted({int(y) for _, y in rows})
    require(len(rows) == 490 and values == [4, 6, 8, 10, 12, 14, 15, 16], values)
    print('degree 15, including overflow', len(rows), values)


def witness(y):
    if y % 2:
        return '0'*((y-11)//2)
    a = (y & -y).bit_length()-1
    u = y >> a
    return '10'*(a-2)+'1' if u == 1 else '10'*(a-1)+'1'+'0'*((u-1)//2)


def families(exe):
    tests = [(witness(y), y) for y in range(4, 257) if y % 2 == 0 or y >= 15]
    tests = [(w, y) for w, y in tests if len(w) <= 28]
    requested = [(w, y, 2) for w, y in tests]
    for (w, y), (A, B) in zip(tests, ghosts(exe, requested)):
        require(first(B)[0] == y and first(A)[0] == 2**w.count('1'), w, y)
    print('constructed second orders', len(tests), 'largest', max(y for w, y in tests))


def check_threshold(exe, same):
    """Revisit the equal-sign rises without assuming an upper bound on e₂."""
    ratios = Counter()
    probes = []
    rows = ghosts(exe, [(w+'00', 7*d, 2) for w, d in same])
    for (w, d), (_, b) in zip(same, rows):
        h = len(b)-len(b.lstrip('0'))
        require(h > 5*d, w, d, h)
        if h > 7*d:
            ratios['>7'] += 1
            # E₂ at 9d contributes before the delayed correction.
            probes.append((w+'000', 9*d, None, False))
        else:
            ratios[str(Fraction(h, d))] += 1
            probes.append((w+'000', h+2*d, 3-int(b[h]), h < 7*d))
    rows = ghosts(exe, [(w, h, 2) for w, h, _, _ in probes])
    for (w, h, sign, expected), (_, b) in zip(probes, rows):
        if sign is None:
            require(first(b)[0] == h, w, h)
        else:
            matches = not b[:h].strip('0') and int(b[h]) == sign
            require(matches == expected, w, h, sign, expected)
    return ratios


def check(exe, batch, threshold=False):
    # At length <= 7 the first order is bounded by 3^8-1, use a smaller
    # experimental cap and reject any first-order overflow explicitly.
    counts = Counter()
    starts = list(ghosts(exe, [(w, 512, 2) for w in batch]))
    probes = []
    same = []
    for w, (A, B) in zip(batch, starts):
        d, alpha = first(A)
        require(2*d <= 512, w, d)
        e = len(B)-len(B.lstrip('0'))
        if 2*e < 3*d:
            continue
        if 3*e > 5*d:
            kind, h, sign = 'above', 5*d, 3-alpha
        elif 3*e < 5*d:
            kind, h, sign = 'below', 3*e, int(B[e])
        else:
            sign = (int(B[e])-alpha) % 3
            kind, h = ('opposite' if sign else 'same'), 5*d
        if kind == "same":
            same.append((w, d))
        counts[kind] += 1
        probes.append((w+'0', d, alpha, 3*d, alpha))
        for g in range(2, 5 if sign else 3):
            probes.append((w+'0'*g, d, alpha, h+2*d*(g-2), sign if g%2 == 0 else 3-sign))
    rows = ghosts(exe, [(w, h, 2) for w, d, alpha, h, sign in probes])
    for (w, d, alpha, h, sign), (A, B) in zip(probes, rows):
        require(first(A) == (d, alpha), w, d)
        if sign:
            require(first(B) == (h, sign), w, h, sign)
        else:
            require(not B.strip('0'), w, h)
    ratios = check_threshold(exe, same) if threshold and same else Counter()
    return counts, len(probes), ratios


if __name__ == '__main__':
    ap = ArgumentParser(description=__doc__)
    ap.add_argument('ghost', type=Path)
    ap.add_argument('--jobs', type=int, default=1)
    ap.add_argument('--length', type=int, default=6, choices=range(1, 8))
    ap.add_argument('--threshold', action='store_true',
                    help='also test the 7d signed step criterion on equal-sign rises')
    args = ap.parse_args()
    exe = args.ghost.resolve()
    labels()
    families(exe)
    words = [''.join(w)+b for n in range(args.length) for w in product('012', repeat=n) for b in '12']
    counts, probes, ratios = Counter(), 0, Counter()
    with ThreadPoolExecutor(args.jobs) as pool:
        batches = [words[i:i+16] for i in range(0, len(words), 16)]
        for groups, n, seen in pool.map(lambda batch: check(exe, batch, args.threshold), batches):
            ratios.update(seen)
            counts.update(groups)
            probes += n
    print('unit endings', len(words), 'eligible', sum(counts.values()), dict(counts))
    print('signed zero tests', probes)
    if args.threshold:
        require(sum(ratios.values()) == counts['same'])
        print('equal-sign threshold tests', sum(ratios.values()), 'ratios', dict(ratios))
