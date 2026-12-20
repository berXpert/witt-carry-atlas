"""Check the proposed scale obstruction using three independent inputs.

The paired graph is experimental. The tree contains only first orders.
The small signed examples are recomputed from integral Witt ghosts.
"""
from argparse import ArgumentParser
from collections import Counter
from math import gcd
from pathlib import Path
from runpy import run_path

from gap_counts import read_tree

ROOT = Path(__file__).resolve().parents[1]


def require(ok, *why):
    if not ok:
        raise ValueError(why)


def signed():
    responses = run_path(str(ROOT/'ternary/pairs/ghost.py'))['responses']

    def first(poly):
        return next((i, 1 if x == 1 else -1) for i, x in enumerate(poly) if x)

    def read(w):
        a, z = list(responses(w, 80))[-2:]
        b = [(v-u) % 3 for u, v in zip(a, z)]
        k = [(v-(a[i//3] if i % 3 == 0 else 0)) % 3 for i, v in enumerate(b)]
        return first(a), first(b), first(k)

    for v, D, m, c in [('1022', 13, 12, -1), ('1011', 12, 13, 1)]:
        require(read(v)[0] == (D, c) and read(v+'0')[0][0] == m, v)
        a, _, k = read(v+'00')
        require(a[0] == m and k == (3*D, -c), v, k)
        for b in '12':
            w = v+'00'+b+b
            a, h, _ = read(w)
            require(a == (2*m+3*D, c) and h == (6*m, 1 if b == '2' else -1), w)
            print(w, 'A', a, 'B', h, 'K before pair', k)


def obstruction(d, e):
    require(e % 6 == 0, d, e)
    if e % 9 and d % 3 == 0:
        require(d % 18 == 0, d, e)
    k = gcd(d, e)
    if (d//k) % 3 and (e//k) % 3:
        require(k % 9 == 0, d, e, k)
        return True
    return False


def graph():
    cap = 243
    g = [tuple(map(int, l.split())) for l in
         (ROOT/'ternary/pairs/pairs243.txt').read_text().splitlines()]
    seen, queue = {0}, [0]
    for i in queue:
        for j in g[i][2:]:
            if j not in seen:
                queue.append(j)
                seen.add(j)
    require(len(seen) == len(g))
    units = {j for row in g for j in row[-2:]}
    band = {(d, e) for d, e, *_ in g if 2*e < 3*d < 3*e and e <= cap}
    both = sorted((d, e) for d, e in band if obstruction(d, e))
    print('graph band pairs', len(band), 'both reduced entries prime to 3', both)

    counts = Counter()
    for i, (D, F, z, _, _) in enumerate(g):
        m = g[z][0]
        if 6*m > cap:
            continue
        for b in (1, 2):
            def repeat(index):
                return g[g[g[index][2+b]][2+b]][:2]
            if i in units and 3*F > 4*m:
                d, e = repeat(z)
                require(e == 6*m and min(d, 6*m) == min(3*F, 6*m), i, b)
                counts['one zero'] += 1
            zz = g[z][2]
            require(g[zz][0] == m and 2*m < 3*D, i)
            d, e = repeat(zz)
            require(e == 6*m and min(d, 6*m) == min(2*m+3*D, 6*m), i, b)
            counts['two zeros'] += 1
    print('forward tests', dict(counts))

    sizes = Counter()
    for m in range(1, cap//6+1):
        if m % 3 == 0:
            continue
        actual = {d for d, e in band if e == 6*m}
        one = {3*h for D, h, *_ in g if D == m and 4*m < 3*h < 6*m}
        flat = {5*m for D, h, *_ in g if D == m and h > m}
        rise = {2*m+3*D for D, h, z, *_ in g if g[z][0] == m and 2*m < 3*D < 3*m}
        require(actual == one | flat | rise, m, actual, one, flat, rise)
        require(len(actual) == len(one)+len(flat)+len(rise), m)
        sizes.update(one=len(one), flat=len(flat), rise=len(rise))
        if m <= 12:
            print('m', m, 'e', 6*m, 'first orders', sorted(actual))
    print('spectrum through 243', dict(sizes), 'total', sum(sizes.values()))


def tree(path):
    d = read_tree(path)
    origins = Counter()
    eligible = set()
    tested = reduced = 0
    for w, n in d.items():
        if len(w) > 11:
            continue
        # min(d(w1), d(w2)) is min(e(w), 2d(w)). The band is strict.
        e = min(d[w+'1'], d[w+'2'])
        if not 2*e < 3*n < 3*e:
            continue
        tested += 1
        reduced += obstruction(n, e)
        m = e//6
        if m % 3 == 0:
            continue
        eligible.add((n, e))
        require(w[-1:] in ('1', '2') and w[-2] == w[-1], w)
        z = w[:-2]
        require(d[z] == m and (not z or z.endswith('0')), w, m)
        if len(z) < 2:
            require(n == 5*m, w)
            origins['base'] += 1
        elif z.endswith('00'):
            D = d[z[:-2]]
            require(n == 2*m+3*D and D <= m, w, D, m, n)
            origins['rise' if D < m else 'flat'] += 1
        else:
            r = z[:-1]
            h = min(d[r+'1'], d[r+'2'])
            require(d[r] == m and n == 3*h and h % 6 == 0, w, m, n)
            origins['one'] += 1
    print('tree band words', tested, 'both reduced entries prime to 3', reduced)
    print('tree with 3 not dividing m', sum(origins.values()), 'pairs', len(eligible), dict(origins))


if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('--tree', type=Path, help='power_tree 12 7 output')
    args = p.parse_args()
    signed()
    graph()
    if args.tree:
        tree(args.tree)
