"""Compare the coefficient rule against the full short census and a selected panel."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

from seed import coefficients
from mode import reading
from beyond import resolve
from targets import neg

base = Path(__file__).resolve().parents[1]


def census(folder, n):
    with (folder / f'atlas{n}').open() as f:
        return {''.join(w): tuple(map(int, line.split()))
                for w, line in zip(product('012', repeat=n), f, strict=True)
                if '0' not in w}


def panel():
    rows = {}
    for line in (base / 'cover/results.txt').read_text().splitlines():
        if line.startswith('122') and '0' not in line.split()[0]:
            w, _, _, _, *values = line.split()
            d, D, p, q, P, Q = map(int, values)
            rows[w] = d, None, p, q
            rows[neg(w)] = D, None, P, Q
    return rows


def test(rows, n, seeds):
    counts = Counter()
    for w, (_, _, p, q) in rows.items():
        if w[0] == '2':
            continue
        orders = []
        for x in (w, neg(w)):
            a, e, y, z = rows[x]
            b, d, m = resolve(x, seeds, n) if n else reading(x)
            bound = 5*d//2 + (len(seeds[x[:n]][3]) if n else 0)
            assert d == a and min(y, z) == 2*d
            assert b == (1 if y > z else 2 if y < z else 0)
            if e is not None:
                assert (e == 2*d if b else e > 2*d)
            if b or e is not None:
                actual = max(y, z) if b else e
                assert (m == actual if m is not None else actual >= bound), x
            orders.append(m)
        failed = (p, q) != rows[neg(w)][2:][::-1]
        if not b:
            assert not failed
            counts['off'] += 1
        elif orders == [None, None]:
            counts['open'] += 1
            counts['miss'] += failed
        else:
            assert failed == (orders[0] != orders[1])
            counts['failure' if failed else 'match'] += 1
    return [counts[key] for key in ('off', 'match', 'failure', 'open', 'miss')]


if __name__ == '__main__':
    tables = {n: {w: row for w, *row in coefficients(n)} for n in (7, 9)}
    print('length seed pairs off match failure open failures_in_open')
    for k in [*range(1, 14), 17]:
        t = panel() if k == 17 else census(Path(sys.argv[1]), k)
        if k % 2 == 0:
            d = 2*3**(k//2-1)
            assert len(t) == 2**k
            assert all(a >= 2*d and e == p == q == 3*d for a, e, p, q in t.values())
            continue
        assert len(t) == (416 if k == 17 else 2**k)
        for n in (0, 7, 9):
            if n <= k:
                print(k, n, len(t)//2, *test(t, n, tables.get(n)))
