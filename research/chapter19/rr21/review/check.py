"""RR21. Project the full RR8 table and evaluate products on all sites."""
from collections import Counter, defaultdict
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")

ROWS = Path(__file__).resolve().parents[2] / 'rr8/image/rows.txt'


def project():
    counts = Counter()
    targets = defaultdict(set)
    pieces = defaultdict(set)
    lines = ROWS.read_text().splitlines()
    assert len(lines) == 26376
    for row in lines:
        key, h, c, n = row.split()
        assert len(key) == 30
        p = tuple(map(int, key[:14] + key[15:29]))
        counts[p] += int(n)
        targets[p].add((int(h), int(c)))
        pieces[h == '32808'].add(p)
    assert sum(counts.values()) == 56 * 2 * 3**8
    assert all(n % 3 == 0 for n in counts.values())
    hist = Counter(n // 3 for n in counts.values())
    trials = sum(n * k for n, k in hist.items())
    assert trials == 56 * 2 * 3**7 < 1_000_000
    print('trials', trials, 'sites', len(counts), 'fiber loss', trials-len(counts))
    print('fiber size and frequency', sorted(hist.items()))
    print('site loss from RR8', len(lines)-len(counts))
    for label, i in [('depth', 0), ('head trit', 1)]:
        print(label, 'conflicting sites', sum(len({t[i] for t in ts}) > 1
                                               for ts in targets.values()))
    conflicts = Counter(tuple(sorted(ts)) for ts in targets.values() if len(ts) > 1)
    print('joint conflicts', sum(conflicts.values()), sorted(conflicts.items()))
    grid, residual = pieces[True], pieces[False]
    assert grid.isdisjoint(residual)
    print('grid', len(grid), 'residual', len(residual))
    return grid, residual


def pack(column):
    pos = neg = 0
    for a in column:
        pos = (pos << 1) | (a == 1)
        neg = (neg << 1) | (a == 2)
    return pos, neg


def product(v, w):
    a, b = v
    c, d = w
    return (a & c) | (b & d), (a & d) | (b & c)


def insert(basis, v):
    a, b = v
    while a | b:
        i = (a | b).bit_length() - 1
        if a >> i == 0:
            a, b = b, a
        if i not in basis:
            basis[i] = (a, b)
            return (a, b)
        # Subtract the normalized pivot row in F3.
        c, d = basis[i]
        z, w = ~(a | b), ~(c | d)
        a, b = (a & w) | (b & c) | (z & d), (b & w) | (a & d) | (z & c)
    return None


def ranks(points):
    basis = {}
    insert(basis, ((1 << len(points))-1, 0))
    linear = []
    for column in zip(*points):
        v = insert(basis, pack(column))
        if v:
            linear.append(v)
    values = [1, len(basis)]
    frontier = linear
    for degree in range(2, 7):
        new = []
        for v in frontier:
            for w in linear:
                row = insert(basis, product(v, w))
                if row:
                    new.append(row)
        frontier = new
        values.append(len(basis))
    return values


def main():
    grid, residual = project()
    G, R = sorted(grid), sorted(residual)
    g, r, x = ranks(G), ranks(R), ranks(G+R)
    print('d H_G H_R H_X defect')
    for d, (a, b, c) in enumerate(zip(g, r, x)):
        assert max(a, b) <= c <= a+b
        print(d, a, b, c, a+b-c)


if __name__ == '__main__':
    main()
