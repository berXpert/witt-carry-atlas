"""Ternary linear algebra on graph presentations, using exclusive precision."""
from math import comb

if not __debug__:
    raise RuntimeError("enable assertions")


def column(i, step, eps, c, n):
    # (eps*t + c*t^(1+step))^i
    out = [0]*n
    for k in range(i+1):
        j = i+k*step
        if j >= n:
            break
        out[j] = comb(i, k)*eps**(i-k)*c**k % 3
    return out


def rank(rows):
    pivots = {}
    for row in rows:
        for j, a in enumerate(row):
            if not a:
                continue
            if j not in pivots:
                pivots[j] = [x*a % 3 for x in row]
                break
            row = [(x-a*y) % 3 for x, y in zip(row, pivots[j])]
    return len(pivots)


def graph(n, modulus):
    q = (n+2)//3
    roots = range(q)
    # Boundary columns, followed by extra relations.
    relations = [[int(i == r) for i in roots] +
                 [-int(j == 3*r) for j in range(n)] for r in roots]
    if modulus:
        relations += [[0]*q+[int(j == r) for j in range(n)]
                      for r in range(0, n, modulus)]
    probes = {}
    for i in range(n):
        if modulus and i % modulus == 0:
            continue
        row = [int(i == 3*r) for r in roots]+[int(i == j) for j in range(n)]
        assert all(sum(a*b for a, b in zip(row, x)) % 3 == 0 for x in relations)
        probes[i] = row
    assert rank(relations)+rank(probes.values()) == n+q
    return probes


def fixed(indices, differences):
    # Find all tangent-fixed coordinate readings. Rank rules out any extras.
    rows = [[col[j] for j in indices] for i in indices for col in differences[i]]
    result = {j for j, a in zip(indices, zip(*rows)) if not any(a)}
    assert rank(rows) == len(indices)-len(result)
    return result


def check(n):
    q = (n+2)//3
    differences = [[] for _ in range(n)]
    for eps in (1, 2):
        for step in range(1, n+1):
            for c in (1, 2):
                s = [column(i, step, eps, c, n) for i in range(n)]
                for r in range(q):
                    small = column(r, step, eps, c, q)
                    assert s[3*r] == [small[j//3] if j % 3 == 0 else 0 for j in range(n)]
                for i, col in enumerate(s):
                    for twist in (0, 1):
                        assert col[i]*eps**twist % 3 == pow(eps, i+twist, 3)
                    if eps == 1:
                        col[i] -= 1
                        differences[i].append(col)
    count = 0
    for m in (0, 3, 9, 27):
        probes = graph(n, m)
        for i, low in graph(n-1, m).items():
            a = (n+1)//3
            assert probes[i] == low[:a]+[0]*(q-a)+low[a:]+[0]
        previous = set()
        for d in range(n+1):
            indices = [j for j in probes if j >= d]
            readings = fixed(indices, differences)
            assert readings == set(indices) & {d, d+int(d % 3 == 0)}
            if d:
                image = previous.intersection(indices)
                assert image == (readings if (d-1) % 3 == 0 else set())
            previous = readings
            if m in (9, 27):
                kernel = [j for j in indices if j % (m//3) == 0]
                assert fixed(kernel, differences) == set(kernel[:1])
                assert readings.intersection(kernel) == ({d} if d in kernel else set())
            count += 1
    return count


print('graph tails', sum(check(n) for n in range(1, 20)))
for offset, level in ((243, 6), (459, 4)):
    h = 15*6561+offset
    assert h < 98875 and h % 2 == 0 and (h-1) % 3
    assert next(b for b in range(1, 10) if h % 3**b) == level
    print('K1 degree', h, 'first tower level', level, 'feed from predecessor', (h-1) % 3)
