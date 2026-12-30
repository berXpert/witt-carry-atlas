"""Audit precursor comparisons and count ties without constructing atlas14/15."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
from runpy import run_path
import sys

sys.path.insert(0, 'research/chapter16/census13')
from check import load, word
from survey import select
lib = run_path('research/chapter16/precursor28/check.py')
mul, mix, cube = (lib[name] for name in ('mul', 'mix', 'cube'))


def val(a):
    return next((i for i, x in enumerate(a) if x), len(a))


def gap(kind, x, h, a, b):
    """Return the first excess and the exclusive cutoff, both in actual degrees."""
    n = x//3
    if kind == 'boundary':
        return val(mix(cube(b, n), mul(a, cube(a, n), n), 0, -b[0], n)), n
    if kind == 'equal':
        return val(mix(a, b, 0, -1, n)), n
    if kind == 'eleven':
        ninth = cube(cube(b, n), n)
        total = mix(a, b, h-x, 1, n)
        other = mul(cube(cube(total, n), n), mul(total, total, n), n)
        return val(mix(ninth, other, 0, -1, n)), n
    assert kind == 'rise' and x%8 == 0
    y = 9*x//8
    n = 2*y//3
    total = mix(a, b, 0, 1, len(a))
    assert val(total) == y-x
    total = total[y-x:]
    square = mul(total, total, n)
    eighth = mul(square, cube(square, n), n)
    ninth = cube(cube(b, n), n)
    return val(mix(ninth, eighth, 0, -b[0], n)), n


def compare(atlas):
    counts, peak, seen = Counter(), {}, {}
    expected = {(n, kind, i) for (n, kind, _), indices in select(atlas).items() for i in indices}
    assert next(sys.stdin).startswith('zero edges checked')
    for row in sys.stdin:
        n, kind, i, x, h, a, b = row.split()
        n, i, x, h = map(int, (n, i, x, h))
        expected.remove((n, kind, i))
        assert atlas[n][i][:2] == (x, h)
        j, cutoff = gap(kind, x, h, bytes(map(int, a)), bytes(map(int, b)))
        assert j < cutoff
        if kind == 'equal':
            m, e, _, _ = atlas[n-3][i//27]
            assert i//27%3 and i%27 in (4, 8) and e > 2*m and x == 6*m
        counts[kind] += 1
        depth = 9*x//8 if kind == 'rise' else x
        ratio = Fraction(j, depth)
        if kind not in peak or ratio > peak[kind]:
            peak[kind], seen[kind] = ratio, word(n, i)
    assert not expected
    for kind in sorted(counts):
        print(kind, counts[kind], 'max excess/depth', peak[kind], seen[kind])


def count(atlas, n):
    counts = Counter()
    for i, (x, h, _, _) in enumerate(atlas[n-2]):
        if not i%3:
            counts['Z0b'] += 2
            d, e = atlas[n-3][i//3][:2]
            assert not (i//3%3 and 3*d == 4*e)
            if x == e <= d:
                assert i//3%3 and 3*d < 4*x
                counts['Zab'] += 4
            continue
        if 3*h > 4*x:
            counts['generated' if h == 2*x else 'R0b'] += 2
        if 3*h == 4*x:
            counts['boundary'] += 1
        if i//3%3 and h >= 2*x:
            counts['Rab'] += 2 if h == 2*x else 4
    counts['short'] = short(atlas, n)
    return counts


def short(atlas, n):
    return sum(6 if 3*h == 4*x else 4 for x, h, _, _ in atlas[n-4] if 3*h >= 4*x)


def main():
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit('Use python3 -B audit.py ATLAS_DIRECTORY < SURVEY with assertions')
    atlas = load(Path(sys.argv[1]), 13)
    compare(atlas)
    ties = [sum(1 for i, (x, h, _, _) in enumerate(rows) if i%3 and h == 2*x)
            for rows in atlas]
    for n in range(5, 16):
        counts = count(atlas, n)
        total = sum(counts.values())
        assert counts['generated'] == 2*ties[n-2]
        if n <= 13:
            assert total == ties[n]
            continue
        print(n, 'ties', total, *sorted(counts.items()))
        print(n, 'high per side', ties[n-2], 'unequal flips', 2*ties[n-4])
    for n in (16, 17):
        print(n, 'short only', short(atlas, n))


if __name__ == '__main__':
    main()
