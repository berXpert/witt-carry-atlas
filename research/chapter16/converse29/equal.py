"""Companion sign of the 5/3 comparison, with both children at each live step."""
from collections import Counter
from fractions import Fraction
from runpy import run_path
import sys

lib = run_path('research/chapter16/precursor28/check.py')
off, mul, mix, gap = [lib[name] for name in ('off_grid', 'mul', 'mix', 'gap')]


def delta(a, b, n):
    return gap(a, bytes(-z % 3 for z in b), 3, 5, n)


def visit(k, a, b, tail=''):
    while off(a, 3*k) == k and off(b, 5*k) == 2*k:
        assert k % 3 == 0
        k, a, b = k//3, a[::3], b[::3]
    assert len(a) == k and len(b) == 2*k
    yield tail, delta(a, b, k) == k
    if k % 3:
        return
    for i in (1, 2):
        m = mix(b, mul(a, a, k), k, -i, 2*k)
        if off(m, 5*k) < 2*k:
            continue
        ell = m[::3]
        for c in (1, 2):
            aa = mix(a, mul(ell, ell, k), k//3, -c, k)
            bb = mix(m, mul(m, ell, 2*k), 5*k//3, c, 2*k)
            yield from visit(k, aa, bb, tail + str(i) + str(c))


def main():
    if not __debug__:
        raise SystemExit('Enable assertions')
    counts = Counter()
    peak = 0
    seen = set()
    assert next(sys.stdin).startswith('zero edges checked')
    for line in sys.stdin:
        w, x, h, a, b = line.split()
        x, h = int(x), int(h)
        if len(w) > 13 or 3*h != 5*x or a[0] != b[0]:
            continue
        assert w not in seen
        seen.add(w)
        k = x//3
        a, b = bytes(map(int, a)), bytes(map(int, b))
        assert len(a) == 4*k and len(b) == 2*k
        j = delta(a, b, x)
        if Fraction(j, x) > peak:
            peak, sample = Fraction(j, x), w
        nodes = list(visit(k, a[:k], b))
        assert len(nodes) in (1, 3)
        assert [t for t, yes in nodes if yes] == ([''] if j >= k else []), w
        counts[len(nodes), j >= k] += 1
    assert len(seen) == 6384 and peak < Fraction(8, 9)
    print('equal signs at 5/3', len(seen), 'entries, maximum gap/depth', peak, sample)
    for (size, long), count in sorted(counts.items()):
        print('  states', size, 'long at entry', long, 'count', count)


if __name__ == '__main__':
    main()
