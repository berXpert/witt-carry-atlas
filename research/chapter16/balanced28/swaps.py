"""Exact balanced ranks and intersections with coordinate permutations of the kernel."""
from collections import Counter
from itertools import permutations, product
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from central.central import witness
from suffix27.central import rank


def relations(cols):
    basis = {}
    for i, col in enumerate(cols):
        z = [int(i == j) for j in range(len(cols))]
        row = list(col)
        for h, t in enumerate(row):
            if t == 0:
                continue
            if h not in basis:
                basis[h] = [t*x%3 for x in row], [t*x%3 for x in z]
                break
            v, w = basis[h]
            row[:] = [(x-t*y)%3 for x, y in zip(row, v)]
            z = [(x-t*y)%3 for x, y in zip(z, w)]
        else:
            assert not any(sum(c*x for c, x in zip(z, r))%3 for r in zip(*cols))
            yield z


def letters(q):
    groups = {}
    for e in product(range(3), repeat=q):
        key = tuple(e.count(i) for i in range(3))
        if max(key)-min(key) <= 1:
            groups.setdefault(key, []).append(e)
    return groups


def levels(labels, family, old):
    """An ascending unequal pair denotes +, a descending one denotes -."""
    by_label = dict(zip(labels, family))
    groups = [[] for _ in range(len(labels[0])//2+1)]
    for label in labels:
        terms = {label: 1}
        negatives = 0
        for k in range(0, len(label)-1, 2):
            a, b = label[k:k+2]
            if a == b:
                continue
            negatives += int(a > b)
            sign = 1 if a < b else -1
            terms.update({e[:k]+(b, a)+e[k+2:]: sign*c for e, c in terms.items()})
        cols = [by_label[e] for e in terms]
        groups[negatives].append([sum(c*x for c, x in zip(terms.values(), row))%3
                                  for row in zip(*cols)])
    assert rank(old+sum(groups, [])) == rank(old+family)
    print('minus counts in order, size and gain',
          [(len(g), rank(old+g)-len(old)) for g in groups])


def profile(n, labels, kernel):
    q = len(labels[0])
    hist = Counter()
    if kernel:
        index = {e: i for i, e in enumerate(labels)}
        for p in permutations(range(q)):
            if p == tuple(range(q)):
                continue
            order = [index[tuple(e[i] for i in p)] for e in labels]
            moved = [[row[i] for i in order] for row in kernel]
            common = 2*len(kernel)-rank(kernel+moved)
            hist[common] += 1
            if n == 8:
                if sum(i == j for i, j in enumerate(p)) == 2:
                    assert common == 3
                print(''.join(map(str, p)), common)
    else:
        hist[0] = factorial(q)-1
    assert sum(hist.values()) == factorial(q)-1
    print('kernel', len(kernel), 'permuted intersection multiplicities', sorted(hist.items()))


def inspect(n, xs, rows):
    q = n-1-(n-1)//2
    groups = letters(q)
    labels = sum(groups.values(), [])
    d = n+1
    assert all(len(row) == d+len(labels) and max(row) <= 2 for row in rows)
    assert xs == (list(range(105))+[162, 163, 164] if n == 11 else
                  list(range(108 if n == 12 else 3**((n-1)//2))))
    cols = list(zip(*rows))
    old, family = cols[:d], cols[d:]
    assert rank(old) == d
    by_label = dict(zip(labels, family))
    gains = [(key, len(es), rank(old+[by_label[e] for e in es])-d) for key, es in groups.items()]
    r = rank(cols)
    print(n, 'baseline', d, 'type size gain', gains, 'union', r-d)
    kernel = [z[d:] for z in relations(cols)]
    assert len(kernel) == rank(kernel) == len(cols)-r
    levels(labels, family, old)
    profile(n, labels, kernel)
    if n == 11:
        first = rows[:105]
        assert rank(first[:102]) == 100 and rank(first) == 101
        z, = relations(list(zip(*first)))
        residuals = [sum(c*x for c, x in zip(z, row))%3 for row in rows[105:]]
        assert residuals == [2, 1, 1]
        print('relation through x=104', ''.join(map(str, z)), 'extra values', *residuals)
    if n >= 11:
        det, selected, _ = witness(rows, d+90)
        omitted = [x for i, x in enumerate(xs) if i not in selected]
        print('minor', d+90, 'det', det, 'omit prefixes', *omitted)


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) > 2:
        raise SystemExit('Use Python with assertions and optionally supply balanced.txt')
    path = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).with_name('balanced.txt')
    data = {n: ([], []) for n in range(5, 13)}
    for line in path.read_text().splitlines():
        n, x, base, family = line.split()
        assert len(base) == int(n)+1
        xs, rows = data[int(n)]
        xs.append(int(x))
        rows.append(list(map(int, base+family)))
    for n, (xs, rows) in data.items():
        inspect(n, xs, rows)
