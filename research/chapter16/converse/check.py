"""Check the pre-exception filters from signed-order tables only."""
from pathlib import Path
from collections import Counter
from fractions import Fraction
import sys

root = Path(sys.argv[1])


def read(n):
    rows = [tuple(map(int, row.split())) for row in
            (root / f'atlas{n}').read_text().splitlines()]
    assert len(rows) == 3**n
    return rows


ratios = Counter()
print('stem  R_ties  R_survivors  Z_ties  Z_unresolved  opposite0  double0  canonical')
for n in range(1, 10):
    prev = read(n - 1) if n > 1 else [(1, 4, 2, 2)]
    end = read(n + 3)
    counts = [0] * 7
    for i, (x, h, p, q) in enumerate(read(n)):
        r, k = prev[i // 3][:2]
        R = bool(i % 3)
        if R and 3*h == 4*x:
            raised = max(end[27*i + t][0] for t in (5, 7))
            assert 4*x < raised and 3*raised < 13*x
            ratios[Fraction(raised, x)] += 1
            if i // 3 % 3:
                assert k == 2*r and 4*x == 9*r
            else:
                assert x == 2*r and 3*k > 6*r
                assert n >= 3
        for a in (0, 1, -1):
            for b in (1, -1):
                for c in (1, -1):
                    d, e = end[27*i + (a % 3)*9 + (b % 3)*3 + c % 3][:2]
                    if a == 0:
                        if d <= e:
                            continue
                        assert e == 6*x
                        if R and h == 2*x:
                            assert b == c and (d > e) == (b == (-1 if p > q else 1))
                            counts[6] += d > e
                        elif R:
                            assert 3*h == 4*x and b == -c
                            counts[4] += 1
                        else:
                            assert k == x and 3*r == 4*x and b == c
                            counts[5] += 1
                        continue
                    # These are exactly the raised children at final ties.
                    if R:
                        if h < 2*x:
                            continue
                        s = (p > q) - (p < q)
                        if (s - a - c) % 3:
                            continue
                        j = h if h > 2*x else max(p, q)
                        counts[0] += 1
                    else:
                        if k != x or r < x or c != -a:
                            continue
                        counts[2] += 1
                        if r == x:
                            counts[3] += 1  # difference A(v)-B(v) unavailable
                            continue
                        j = min(3*x, x+r)
                    assert e == 9*x and d > 6*x
                    if 3*j < 7*x:
                        assert d == 3*j
                    elif (3*j == 7*x) == (a == b):
                        assert d == 7*x
                    elif 3*j > 7*x and 2*j < 5*x:
                        assert d == 3*j
                    else:
                        counts[1 if R else 3] += 1
    assert counts[6] == sum(d > e for d, e, _, _ in end)
    print(n, *counts)
print("R opposite-sign delayed order / stem order")
for ratio, count in sorted(ratios.items()):
    print(ratio, count)
