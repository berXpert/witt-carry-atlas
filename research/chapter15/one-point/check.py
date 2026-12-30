"""Cross-check the two archived censuses. Optionally replay at x=1."""
import argparse
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

CHAPTER = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CHAPTER))
from cartier.check import predict


def eligible(k, h):
    return 1 <= h < k and k % 3 != 2


def archive():
    # Compare all common fields, including both trits in each surviving pair.
    rows = (CHAPTER / 'review/centers.txt').read_text().splitlines()
    other = (CHAPTER / 'cartier/rows.txt').read_text().splitlines()
    assert len(rows) == 55 and len(other) == 45
    values = {}
    for i, line in enumerate(rows):
        data = list(map(int, line.split()))
        k, h, d0, _, c0, _, _, _, d1, _, c1, lead, left, right = data
        assert 1 <= h <= k <= 10 and i == k*(k-1)//2 + h-1
        if k <= 9:
            fields = other[i].split()
            indices = (0, 1, 4, 5, 7, 11, 9, 10, 12, 13, 15, 19, 17, 18)
            assert data == [int(fields[j]) for j in indices]
            if eligible(k, h):
                assert int(fields[14]) == 3*c1+1
        if eligible(k, h):
            assert d0 == d1 == 4*3**k and c0 < c1
            assert left == 0 and right in (1, 2) and lead == -right % 3
            assert 3*c1+1 <= 8*3**k
            assert predict(k, h)[1] == c0
            values[k, h] = (c0, c1, right)
    assert len(values) == 33
    for k in sorted({k for k, h in values}):
        origins, ones, pairs = set(), set(), set()
        for h in range(1, k):
            c0, c1, _ = values[k, h]
            origins.add(c0)
            ones.add(c1)
            pairs.add((c0, c1))
        print(f'k={k} placements={k-1} distinct c0={len(origins)} c1={len(ones)} pairs={len(pairs)}')
        assert len(ones) == len(pairs) == k-1

    groups = defaultdict(list)
    for h in range(1, 12):
        groups[predict(12, h)[1]].append(h)
    ties = {c: hs for c, hs in groups.items() if len(hs) > 1}
    assert ties == {906201: [4, 7, 10]}
    print('k=12 predicted c0 ties:', ties)
    return values, ties[906201]


def measure(driver, k, h):
    word = '1'*(2*h) + '2' + '1'*(2*(k-h)) + '2'
    cap = 8*3**k
    raw = subprocess.check_output([driver, word, '1', str(cap)]).rstrip(b'\n')
    assert len(raw) == cap+1 and not raw.strip(b'012')
    f = [a-48 for a in raw]
    m = 4*3**k
    assert not any(f[:m]) and f[m] != 0 and not any(f[1::2])
    p = next(i for i, a in enumerate(f) if i % 3 and a)
    # c is in s=x-1. At j=0 the missing coefficient has value zero.
    def first(a, b):
        for j in range((cap-1)//3+1):
            left = f[3*j-1] if j else 0
            coef = (left + a*f[3*j] + b*f[3*j+1]) % 3
            if coef:
                return j, coef
        raise ValueError(('no survivor', k, h, a, b, cap))

    c, lead = first(0, -1)
    print(f'k={k} h={h} cap={cap} p={p} c1={c} pair=({f[3*c-1]},{f[3*c+1]})')
    assert p == 3*c+1 and first(0, 1) == (c, -lead % 3)
    for a in (-1, 1):
        assert first(a, -1) == (m//3, a*f[m] % 3)
    return c, f[3*c+1]


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--driver', help='path to the G4 ghosts executable')
    args = parser.parse_args()
    values, pilot = archive()
    if args.driver:
        for h in range(1, 10):
            assert measure(args.driver, 10, h) == values[10, h][1:]
        tests = [measure(args.driver, 12, h) for h in pilot]
        assert len({c for c, right in tests}) == len(pilot)
