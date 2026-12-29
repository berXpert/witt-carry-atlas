"""Independent RR33 comparison via multiplication in degrees one and two."""
from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv) != 2:
    raise SystemExit("use python3 check.py /tmp/wca-rr28")

root = Path(__file__).resolve().parents[2]
ops = run_path(str(root / 'rr28/ops.py'))
load, chart, filtration, insert, pack, mul, plus = (
    ops[k] for k in ('load', 'small_chart', 'filtration', 'insert',
                     'pack', 'multiply', 'plus'))
R = load(Path(sys.argv[1]) / '45.txt', 708)
O, E, M = ([p for p in R if chart(p) == t] for t in 'OEM')
file = root / 'rr29/review/shifted.txt'
small = [[(E + M)[int(i)] for i in line.split()] for line in file.read_text().splitlines()]


def minima():
    for sign in (1, 2):
        H = [p for p in O if p[0]*p[26] % 3 == sign]
        other = [p for p in O if p not in H]
        for j, k, A, B, C in product(range(3), repeat=5):
            if A == C:
                continue
            extra = [p for p in other if p[11] == j*p[0] % 3 and p[17] == k*p[0] % 3
                     and (p[20] == A*p[0] % 3 or
                          (p[20] == C*p[0] % 3 and p[14] == B*p[0] % 3))]
            for i, em in enumerate(small):
                yield sign, A, i, H + extra + em


def signature(W):
    x, X, v, h, s, c, V = (pack(p[i] for p in reversed(W))
                            for i in (0, 5, 14, 20, 21, 26, 35))
    z = ((1 << len(W))-1, 0)
    _, (C1, K1), (C2, _) = filtration(W, 2)
    assert all(not insert(K1, t) for t in (x, c, s))
    G = [mul(p, t) for p in (h, mul(h, h)) for t in (x, c, s)]
    assert all(insert(C1, g) for g in G)

    def rank(t):
        B = C2.copy()
        for g in G:
            insert(B, mul(g, t))
        return len(B)-len(C2)

    return tuple(map(rank, (plus(x, z), plus(s, z), plus(X, h),
                            plus(X, h[::-1]), v, V, plus(plus(x, h), c))))


seen = set()
counts = Counter()
for sign, A, i, W in minima():
    assert len(set(W)) == len(W) == 184
    seen.add(frozenset(W))
    n = sum(not p[20] for p in W)
    sig = signature(W)
    if n == 64:
        assert sig[:4] == (4, 4, 3, 3) and sig[6] == sign+1
    elif n == 66:
        assert sig[:2] == ((3, 4) if A == 1 else (4, 3))
        assert sig[2:4] == ((2, 3) if A == sign else (3, 2))
    else:
        assert n == 70
    if n != 70:
        assert sig[4:6] == ((4, 4), (3, 4), (4, 3))[i]
    counts[n, sig] += 1

assert len(seen) == 972
for n in (64, 66, 70):
    rows = sorted((s, c) for (m, s), c in counts.items() if n == m)
    assert sum(c for s, c in rows) == 324
    print(n, 'parents, distinct signatures', len(rows))
    for s, c in rows:
        print(*s, 'count', c)
