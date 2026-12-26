"""Finite certificates for the plane of differences at length twelve."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys

axes = (972, 984, 988, 990)
triangle = (972, 984, 990)
checks = {
    1: [(1, 1, 1, 1)],
    2: [(1, -1, 0, 0), (0, 1, 1, -1), (-1, 0, -1, 1)],
    3: [tuple(int(i != j) for j in range(4)) for i in range(4)],
}


def apply(H, v):
    return tuple(sum(a * b for a, b in zip(row, v)) % 3 for row in H)


def wt(v):
    return sum(x != 0 for x in v)


def read_pairs(filename):
    lines = Path(filename).read_text().splitlines()
    for line in lines[1:]:
        u, v, p, q, entries = line.split()
        assert len(u) == len(v) == 12
        assert {abs(int(a) - int(b)) for a, b in (p.split(','), q.split(','))} == {0, 162}
        delta = {int(k): int(x) for k, x in (z.split(':') for z in entries.split(','))}
        assert set(delta.values()) <= {1, 2}
        yield u, v, delta


folder = Path(__file__).resolve().parent
pairs = list(read_pairs(folder.parent / "twelve" / "witnesses.tsv"))
assert len({(u, v) for u, v, _ in pairs}) == len(pairs) == 78
assert Counter(len(d) for _, _, d in pairs) == {1: 16, 2: 21, 3: 41}
assert {next(iter(d)) for _, _, d in pairs if len(d) == 1} == set(axes)
planes = []
for T in combinations(axes, 3):
    directions = set()
    for _, _, d in pairs:
        if set(d) <= set(T):
            z = tuple(d.get(k, 0) for k in T)
            directions.add(min(z, tuple(-x % 3 for x in z)))
    print(T, 'projective points', len(directions))
    if len(directions) == 13:
        planes.append(T)
assert planes == [triangle]
print('losses checks rank total_terms max_terms minimum_distance')
for r, H in checks.items():
    # Number of image vectors determines rank over the ternary field.
    size = len({apply(H, v) for v in product(range(3), repeat=4)})
    assert size == 3 ** r
    hits = [len(d) + wt(apply(H, tuple(d.get(k, 0) for k in axes)))
            for _, _, d in pairs if len(d) <= r]
    assert min(hits) == r + 1
    assert sum(map(wt, H)) == 4*r
    print(r, len(H), r, sum(map(wt, H)), max(map(wt, H)), min(hits))

# Nonlinear checks require the actual endpoints, not just their differences.
projection = dict(line.split() for line in (folder / 'projection.tsv').read_text().splitlines())
assert set(projection) == {word for u, v, _ in pairs for word in (u, v)}
assert all(len(s) == 4 and set(s) <= set('012') for s in projection.values())
if len(sys.argv) > 1:
    with open(sys.argv[1], 'rb') as rows:
        for word, s in projection.items():
            rows.seek(1151 * int(word, 3))
            row = rows.read(1151)
            assert row[-1:] == b'\n'
            assert ''.join(chr(row[k - 2]) for k in axes) == s


def nonlinear(s):
    a, b, c, d = map(int, s)
    third = {'0000': 1, '2001': 0, '1102': 1}.get(s, a-b-c+d+d*d)
    return ((a+b+c+d) % 3, (a+b+c-d-b*b) % 3, third % 3)


for u, v, delta in pairs:
    for axis, a, b in zip(axes, projection[u], projection[v]):
        assert (int(a) - int(b)) % 3 == delta.get(axis, 0)
print('losses nonlinear_checks minimum_distance')
for r in (1, 2, 3):
    hits = [len(d) + sum(a != b for a, b in zip(nonlinear(projection[u])[:r],
                                                nonlinear(projection[v])[:r]))
            for u, v, d in pairs if len(d) <= r]
    assert min(hits) == r + 1
    print(r, r, min(hits))
