"""Check the six intervals, closed formula and agreement with measured windows."""
from fractions import Fraction as F
from pathlib import Path
import sys

chapter = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(chapter))
from derivative.check import predict

small = {
    2: [52],
    3: [160, 154],
    4: [520, 478, 484],
    5: [1516, 1558, 1456, 1396],
    6: [4432, 4474, 4696, 4312, 4150],
    7: [14152, 13222, 13444, 14032, 12898, 12682],
    8: [40036, 42382, 39688, 40546, 42058, 38926, 37468],
}
bands = {1: (-F(1, 3), -F(1, 6)), 2: (-F(1, 9), -F(1, 18)),
         3: (F(11, 27), F(23, 54))}
for f in (4, 5, 6):
    c = F(162, 26*3**f) + (F(4, 9) if f == 6 else 0)
    bands[f] = c, c+F(9, 3**f)


def interval(k, h, p):
    v, m, q = k-h, 3**h, 3**k
    n = h//3
    # The two geometric sums start at j=5, i.e. i=2 in j=3i-1.
    a = (10, 28, 106)[h-1] if h <= 3 else (
        3*m+19+(27**(n+1)-729)//78+(3**(n+2)-27)//2)
    x = F(a, m)
    y = F(8 if h == 1 else 3+F(3**((h+2)//3+1), m) if h%3 == 1 else 0)
    assert 3 < x < 4 and 0 <= y <= 8
    if h >= 4:
        assert x < F(7, 2) and y <= F(10, 3)
    z = F(p, q)-6
    if v <= 3:
        f = v
        assert z == (x + (8 if v == 3 else -4))/3**v
    else:
        j, rem = divmod(v-4, 3)
        f = 4+rem
        d = 9+3*y/2+(x-F(94, 13)-y/2)/3**j
        assert 4 < d < 21
        assert z == bands[f][0] + d/(3**f*9**j)
    if k >= 9:
        assert bands[f][0] < z < bands[f][1]
    return f


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    regions = sorted(bands.values())
    assert all(b < c for (a, b), (c, d) in zip(regions, regions[1:]))
    count = 0
    for k in range(2, 101):
        ps = []
        last = {}
        for h in range(1, k):
            p = predict(k, h)
            assert p%3 == 1
            f = interval(k, h, p)
            assert last.get(f, 0) < p
            last[f] = p
            ps.append(p)
        assert len(set(ps)) == k-1
        if k in small:
            assert ps == small[k]
        count += len(ps)
    print('recurrence and intervals through k=100:', count)
    rows = (chapter/'census12/rows.txt').read_text().splitlines()[1:]
    assert len(rows) == 44
    for row in rows:
        k, h, _, _, p, p2, _, _, c = map(int, row.split()[:9])
        assert predict(k, h) == p == 3*c+1 < p2
    print('census matches through k=12:', len(rows))
