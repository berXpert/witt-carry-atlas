"""Check the closed origin formula against the C15.4 recurrence and archives."""
import sys
from collections import defaultdict
from pathlib import Path

chapter = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(chapter))
from cartier.check import predict


def closed(k, h):
    L = k//3 - 1
    base = 84 + 3**(k+1) - 81 + 2*3**k + 2*(27**(L+1)-27)//26

    def u(t):
        return (27**t-27)//26 + 3**t-3

    t = (h-1)//3
    if h % 3 == 1:
        delta = u(L+1) + (3 if h == 1 else 0)
    elif h <= 3:
        delta = 3 if h == 3 else 0
    else:
        delta = u(t) + (-2 if h % 3 == 2 else 4)*27**t
    assert (base + delta) % 3 == 0
    return (base + delta)//3


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    rows = (chapter/'review/centers.txt').read_text().splitlines()
    checked = archived = 0
    for k in range(3, 101):
        if k % 3 == 2:
            continue
        groups = defaultdict(list)
        for h in range(1, k):
            c = closed(k, h)
            assert c == predict(k, h)[1], (k, h)
            groups[c].append(h)
            checked += 1
            if k <= 10:
                row = rows[k*(k-1)//2+h-1].split()
                assert [int(row[j]) for j in (0, 1, 4)] == [k, h, c]
                archived += 1
        ties = [g for g in groups.values() if len(g) > 1]
        expected = [[1, 3]] if k == 4 else [list(range(4, k, 3))] if k >= 9 else []
        assert ties == expected, (k, ties)
        if k <= 13:
            print(f'k={k} distinct={len(groups)} ties={ties}')
    print(f'recurrence through k=100: {checked}, observed through k=10: {archived}')
