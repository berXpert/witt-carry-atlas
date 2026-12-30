"""Check the sparse three-component formula against complete Chapter 15 rows."""
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

root = Path(__file__).resolve().parents[2]
ref = run_path(str(root/'chapter15/review/check.py'))
sys.path.insert(0, str(root/'chapter16'))
from suffix27.central import rank


def times_u(row):
    a, b, c = row
    return [0]+c, [(x+y)%3 for x, y in zip(a, c)]+[0], b+[0]


def combine(left, right, sign):
    return tuple([(x+sign*y)%3 for x, y in zip(a, b)]+a[len(b):]
                 for a, b in zip(left, right))


def component(f):
    # u^D f(1+1/u), by Horner in u, u^3 = u+w.
    row = [0], [0], [0]
    for c in ref['translate'](f, 1)+[0]:
        row = times_u(row)
        row[0][0] = c
    assert all(not v or (j+k)%2 for j, block in enumerate(row)
               for k, v in enumerate(block))
    return row


def weighted(row, t):
    for _ in range(2*t+1):
        row = combine(times_u(times_u(row)), row, -1)
    for _ in range(2*t-1):
        row = combine(times_u(row), row, 1)
    return row


def read(row, h):
    a, b, c = row
    steps = []
    q = 1
    while q <= h:
        steps.append(q)
        q *= 3
    return (a[h], -sum(b[h-q] for q in steps)%3,
            sum(c[h-p-q] for p in steps for q in steps if p+q <= h)%3)


def check(n):
    m, j = n+1, (n-1)//2
    width = 3**(n-j-1)
    columns = [[[] for _ in range(width)] for _ in range(4)]
    low = {}
    count = 0
    for x, trits in enumerate(product('012', repeat=n-1)):
        f = ref['response'](''.join(trits)+'0')
        row = component(f)
        if x == 0:
            assert not any(row[1]+row[2]) and not any(row[0][3**n+1:])
        for i in range(1, n+1):
            q, t = 3**i, m-i
            if 2*t > q:
                continue
            v = weighted(row, t)
            parts = read(v, q+2*t)
            correction = sum(read(v, 2*t))%3
            assert low.setdefault(i, correction) == correction
            assert (sum(parts)-correction)%3 == f[3**m-q-2*t]
            count += 1
            if i == n:
                assert not parts[0]
                for block, y in zip(columns, (*parts, sum(parts)%3)):
                    block[x%width].append(y)
    print('n', n, 'identities', count, 'offsets', list(low.values()),
          'last gains A D E sum', [rank([[1]*3**j]+c)-1 for c in columns])


if __name__ == '__main__':
    assert __debug__
    for n in range(3, 7):
        check(n)
