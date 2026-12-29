"""Verify the frozen cut-24 quotient monomials after the blind check."""
from pathlib import Path
from sys import argv

from check import ROWS, insert, pack, product, ranks


def verify(forecast):
    # Reconstruct the partition without using any prediction.
    sites = {}
    for line in ROWS.read_text().splitlines():
        key, h, _, _ = line.split()
        p = tuple(map(int, key[:14] + key[15:29]))
        assert sites.setdefault(p, h == '32808') == (h == '32808')
    points = sorted(sites)
    grid_rank = ranks([p for p in points if sites[p]])
    residual_rank = ranks([p for p in points if not sites[p]])
    residual = pack(int(not sites[p]) for p in points)
    one = ((1 << len(points))-1, 0)
    offsets = [-2187, -729, -243, -81, -27, *range(0, 25, 3)]
    columns = {'Z': one}
    for j, values in enumerate(zip(*points)):
        columns['UV'[j//14] + str(offsets[j%14])] = pack(values)

    basis = {}
    frontier = [insert(basis, one)]
    table = forecast.read_text().split('cut 24 linear defects')[1].splitlines()
    rows = [line.split('|') for line in table if '|' in line and line[0].isdigit()]
    assert len(rows) == 7
    for d, (fields, names) in enumerate(rows):
        degree, g, r, gap, pooled = map(int, fields.split())
        assert (g, r) == (grid_rank[d], residual_rank[d])
        assert d == degree and len(basis) == pooled
        # Insert each candidate with zero values prescribed on G.
        augmented = basis.copy()
        for name in names.split():
            if name == '-':
                continue
            v = residual
            factors = [] if name == '1' else name.split('*')
            assert len(factors) == degree
            for factor in factors:
                v = product(v, columns[factor])
            assert insert(augmented, v), (d, name)
        assert len(augmented) == pooled+gap == g+r
        if d < 6:
            nxt = []
            for v in frontier:
                for column in columns.values():
                    new = insert(basis, product(v, column))
                    if new:
                        nxt.append(new)
            frontier = nxt


if __name__ == '__main__':
    verify(Path(argv[1]))
