"""Check the two-digit identity, construct tie witnesses and compare spectra."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from pathlib import Path
import subprocess
from gap_counts import read_tree

ROOT = Path(__file__).resolve().parents[1]


def graph():
    cap = 243
    rows = [tuple(map(int, line.split())) for line in
            (ROOT/'ternary/divisibility/pairs243.txt').read_text().splitlines()]

    def children(i):
        return rows[i][2:]

    # A zero needs the preceding orders to obtain Q. Retain the incoming
    # scale, capped at cap+1, rather than assigning one scale per vertex.
    seen = {(0, 2)}
    queue = list(seen)
    for i, q in queue:
        d, e = rows[i][:2]
        for b, j in enumerate(children(i)):
            x, y = rows[j][:2]
            new = min(2*x, y) if b else 2*min(d, e)
            state = (j, min(new, cap+1))
            if state not in seen:
                seen.add(state)
                queue.append(state)
    assert len({i for i, _ in seen}) == len(rows)
    unit = {j for i in range(len(rows)) for j in children(i)[1:]}
    ties = {rows[i][0] for i in unit if
            rows[i][0] <= cap//3 and rows[i][1] == 2*rows[i][0]}
    lows = {e for d, e, *_ in rows if e <= cap and e < 2*d}
    assert lows == {3*p for p in ties}
    assert {(2*p, 3*p) for p in ties} <= {r[:2] for r in rows}
    first = {r[0] for r in rows if r[0] <= cap//6}
    print('tie depths', sorted(ties))
    print('low second orders', sorted(lows))
    print('missed by six times first order', sorted(lows-{6*x for x in first}))
    checks = Counter()
    for i, q in queue:
        if q <= cap:
            assert q % 2 == 0
        for a, j in enumerate(children(i)):
            for b, k in enumerate(children(j)):
                d, e = rows[k][:2]
                if e <= cap and e < 2*d:
                    assert b and e == 3*q, (i, q, a, b, d, e)
                    checks['unit-unit' if a else 'zero-unit'] += 1
    print('graph vertices', len(rows), 'decorated', len(queue), 'checks', checks)


def tree(path, suffix):
    d = read_tree(path)
    counts = Counter()
    least = {}
    tied = {}
    below = {}
    for w in d:
        if len(w) == 12:
            continue
        a, b = d[w+'1'], d[w+'2']
        least[w] = min(a,b)
        if a != b:
            assert least[w] == 2*d[w] and w.endswith(('1','2')), w
            tied[w] = '1' if a > b else '2'
        if least[w] < 2*d[w]:
            assert a == b and w.endswith(('1','2')), w
            below[w] = a
        if w.endswith(('1','2')):
            assert 2*d[w+'0'] < 3*d[w], w

    def q(w):
        if not w:
            return 2
        if w[-1] != '0':
            return least[w]
        return 2*min(d[w], d[w[:-1]])

    def decline(v):
        return '2' if tied[v] == '1' else '1'

    @lru_cache(None)
    def witness(w):
        if not w:
            z = '1'
        elif w in below:
            v = witness(w[:-2])
            z = v + decline(v) + '1'
            counts['triple'] += 1
        elif w[-1] == '0' and d[w] > d[w[:-1]]:
            # w = ub0. The rise forces an earlier tied parent u.
            u = w[:-2]
            assert tied[u] == w[-2] and d[w[:-1]] == 3*d[u]
            v = u+'01'
            z = v + decline(v) + '1'
            counts['rise'] += 1
        else:
            z = w+'01'
            counts['double'] += 1
        assert z in tied and d[z] == q(w) and len(z) <= len(w)+2, (w,z)
        return z

    for w in d:
        if len(w) <= 9:
            witness(w)
    declines = set()
    for w, e in below.items():
        assert len(w) >= 2 and e == 3*q(w[:-2]), w
        z = witness(w[:-2])
        v = z + decline(z)
        assert len(z) <= len(w) and d[v] == 2*d[z] and e == 3*d[z]
        declines.add((v, d[v], e))
        if len(v) <= 11:
            assert below[v] == e
            counts['full decline checked'] += 1
        counts['low'] += 1
    print('word checks', counts, 'tie witnesses', witness.cache_info().currsize)
    if suffix:
        cases = sorted(declines)
        queries = ''.join(f'{v} {e} 2\n' for v, _, e in cases)
        rows = subprocess.check_output([suffix.resolve()], input=queries, text=True).splitlines()
        assert len(rows) == len(cases)
        for line, (v,x,e) in zip(rows, cases):
            a,b = line.split()
            assert a[:x] == '0'*x and a[x] != '0', v
            assert b[:e] == '0'*e and b[e] != '0', v
        print('direct ghost checks of distinct declines', len(cases))
    for w in ('11','111','101101','10110011'):
        if w in below:
            z = witness(w[:-2])
            print(w, (d[w],below[w]), 'tie', z, (d[z],2*d[z]), 'decline', z+decline(z))


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--tree',type=Path)
    parser.add_argument('--fast-suffix',type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    graph()
    if args.tree:
        tree(args.tree,args.fast_suffix)
