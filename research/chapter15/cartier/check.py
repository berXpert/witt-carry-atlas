"""Validate the census, compare the derivative induction and group placements."""
from collections import defaultdict
from pathlib import Path
import sys


def require(b, context):
    if not b:
        raise ValueError(context)


def predict(k, h):
    # p = order of s X'_j. d = most recent d(Y_j) with j = 1 mod 3.
    p = [83, 80, 86, 83][min(h, 4)-1]
    d = 137 if h not in (2, 3) else 126
    last = 0
    for j in range(4, k+1):
        r = 3**(j-1)
        if j % 3 == 1 and j > 4:
            if h in (j-1, j-2) or 3*d == 14*(r//27):
                d = 14*r//3
            else:
                d = 5*r+3*(d-5*(r//27))
        if j % 3 == 2 and h != j:
            extra = 3*d-4*r
        elif j % 3 == 0 and h == j:
            extra = 2*r//3-last
        else:
            extra = 0
        require(0 <= extra < 4*r//3 and extra % 3 == 0, (k, h, j))
        p += 6*r+extra
        last = extra
    p += 2*3**k
    return p, (p+(4 if h <= 2 else 1))//3


def check(rows):
    require(len(rows) == 45, 'expected all 45 placements')
    for k in range(1, 10):
        groups = defaultdict(list)
        gaps = []
        for h in range(1, k+1):
            row = rows[k*(k-1)//2+h-1].split()
            q = 3**k
            w = '1'*(2*h)+'2'+'1'*(2*(k-h))+'2'
            require(row[:4] == [str(k), str(h), str(8*q), w], row)
            a, b = [list(map(int, row[i:i+8])) for i in (4, 12)]
            for d, sign, p, c, prev, left, right, lead in (a, b):
                require(0 < d <= p <= 3*c+1 <= 8*q and p%3, row)
                require(sign in (1, 2) and lead in (1, 2), row)
                require((left-right)%3 == lead and 0 <= prev <= 2, row)
            pair = a[3], b[3]
            if w in CONTROLS:
                require(pair == CONTROLS[w], row)
            if k == 3 and h < k:
                require(a[4:7] == [1, 0, 3-h], row)
            if h < k and k%3 != 2:
                require(a[:2] == [4*q, 2-k%3] and b[:2] == [4*q, 2], row)
                require((a[2], a[3]) == predict(k, h), row)
                require(3*a[3] <= 47*q//9+4 < 6*q-3**h-2 <= b[2]-1 <= 3*b[3], row)
                groups[pair].append(h)
                gaps.append(b[3]-a[3])
        repeated = {pair: hs for pair, hs in groups.items() if len(hs) > 1}
        print(f'k={k}: eligible={len(gaps)} distinct={len(groups)} '
              f'minimum_gap={min(gaps, default=None)} collisions={repeated}')


CONTROLS = {'1122': (6, 5), '112112': (17, 17),
            '11211112': (47, 53), '11112112': (46, 51)}

if __name__ == '__main__':
    archive = Path(__file__).with_name('rows.txt').read_text().splitlines()
    if sys.argv[1:] == ['--archive']:
        check(archive)
    elif not sys.argv[1:]:
        replay = sys.stdin.read().splitlines()
        check(replay)
        require(replay == archive, 'replay differs from rows.txt')
    else:
        raise SystemExit('use --archive or provide replay on stdin')
