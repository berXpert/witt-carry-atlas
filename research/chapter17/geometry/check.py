"""All two-digit ternary probe triples. Python 3.10+, standard library."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product


def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def response(word):
    """Exact ghost recursion, leaving each constant digit in its own slot."""
    powers = [[1, 1]]
    for k, digit in enumerate((*word, 0), 1):
        powers = [mul(mul(p, p), p) for p in powers]
        h = [0] * (3**k + 1)
        h[-1] = 1
        for i, p in enumerate(powers):
            for j in range(1, len(p)):
                h[j] -= 3**i * p[j]
        assert h[-1] == 0 and all(v % 3**k == 0 for v in h)
        powers.append([digit] + [v // 3**k for v in h[1:-1]])
    return [v % 3 for v in powers[-1]]


def order(word):
    return next(k for k, v in enumerate(response(word)) if v)


def rank(rows):
    basis = {}
    for row in rows:
        for i in range(len(row)):
            x = row[i]
            if not x:
                continue
            if i not in basis:
                basis[i] = [(x * a) % 3 for a in row]  # x is its own inverse
                break
            row = [(a - x*b) % 3 for a, b in zip(row, basis[i])]
    return len(basis)


def cuts(rows):
    return rank([sum(rows[i:i+3], []) for i in range(0, 9, 3)]), rank(rows)


words = list(product(range(3), repeat=2))
A = [response(w) for w in words]
flag = [int(order(w+(1,)) != order(w+(2,))) for w in words]
assert flag == [0, 1, 1, 0, 0, 0, 0, 0, 0]
degrees = [k for k in range(27) if len({a[k] for a in A}) > 1]
print("Nonconstant degrees", degrees)
print("Scalar flag ranks", cuts([[x] for x in flag]))


@cache
def readings(s):
    return [[a[k] for k in s] for a in A]


@cache
def ranks(s):
    return cuts(readings(s))


def signature(s):
    return tuple(ranks(u) for k in (1, 2, 3) for u in combinations(s, k))


def distances(s):
    rows = readings(s)
    dw = df = 4
    for i, j in combinations(range(9), 2):
        d = sum(a != b for a, b in zip(rows[i], rows[j]))
        dw = min(dw, d)
        if flag[i] != flag[j]:
            df = min(df, d)
    return dw, df


groups = defaultdict(Counter)
counts = Counter()
for s in combinations(degrees, 3):
    d = distances(s)
    groups[signature(s)][d] += 1
    counts[d] += 1
assert sum(counts.values()) == 969
shared, = [sig for sig in groups if groups[sig].keys() == counts.keys()]
print("Rank profiles", len(groups))
print("Shared profile", shared)
print("Distances / all triples / triples in shared profile")
for d in sorted(counts):
    print(d, counts[d], groups[shared][d])

path = [(2, 9, 19), (2, 14, 19), (2, 14, 18), (3, 14, 18),
        (3, 14, 19), (11, 14, 19)]
assert {distances(s) for s in path} == counts.keys()
assert all(signature(s) == shared for s in path)
print("Degrees / distances / transcripts in word order 00 through 22")
for s in path:
    print(s, distances(s), *(''.join(map(str, row)) for row in readings(s)))
