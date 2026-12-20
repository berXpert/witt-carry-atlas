"""Check the two-step equalities and the remaining cases for three digits."""
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
import sys
from scalar_windows import psi

ROOT = Path(__file__).resolve().parents[1]


def scalar():
    for j in range(2, 11):
        cutoff = (3 if j % 2 == 0 else 6)*3**(j//2)
        for k in range(1, cutoff):
            for b in (-1, 1):
                assert psi(b,j,k).numerator % 3 == 0, (j,k,b)
    print("Scalar comparisons passed through index 10")


def audit(d, depth):
    def unit(w):
        return bool(w) and w[-1] != '0'

    def q(w):
        if not w:
            return 2
        if unit(w):
            return min(d[w+'1'], d[w+'2'])
        return 2*min(d[w], d[w[:-1]])

    def p(w):
        if not w:
            return 4
        if unit(w):
            return min(3*d[w], 2*q(w))
        v = w[:-1]
        # min(2d(v),e(v)) is sufficient for the comparison below
        # when v ends in a unit. An equal-pair rise uses the smaller e.
        return min(4*d[w], 3*q(v)) if unit(v) else 4*d[w]

    pairs, triples = Counter(), Counter()
    margin = Counter()
    closest = (0,)
    for w,x in d.items():
        if 1 <= len(w) < depth:
            v = w[:-1]
            assert q(w) == (p(v) if unit(w) else min(2*d[v], 2*q(v))), w
            assert p(w) <= 3*q(v)
            if unit(w):
                assert p(w) == 3*q(v)
        if 2 <= len(w) < depth:
            v = w[:-2]
            gap = 3*q(v)-q(w)
            assert gap >= 0
            a,b = w[-2:]
            if a == '0':
                equal = b != '0' and unit(v) and 3*q(v) <= 4*d[v]
            elif b == '0':
                equal = unit(v) and d[v+a] >= 3*d[v]
            else:
                equal = True
            assert (gap == 0) == equal, w
            pairs[''.join('u' if c != '0' else '0' for c in (a,b)), equal] += 1
        if len(w) < 3:
            continue
        v = w[:-3]
        a,b,c = w[-3:]
        g = 9*q(v)-2*x
        assert g >= 6, (w,g)
        margin[g] += 1
        closest = max(closest, (Fraction(x,q(v)), w, x, q(v)))
        if g == 6:
            triples[w[-3:]] += 1
        if not unit(v) or a != '0' or '0' in (b,c):
            continue
        # q(v) distinguishes the range below 2d. At 2d use the
        # siblings to detect an actual tie and its cancelling sign.
        m = d[v]
        if 4*m < 3*q(v) and q(v) < 2*m and b == c:
            assert x == 3*q(v), w
        if q(v) == 2*m and b == c:
            opposite = '1' if b == '2' else '2'
            assert (x > 6*m) == (d[v+opposite] > 2*m), w
            assert x >= 6*m
    print('Two-step table', pairs)
    print('Three-step checks',sum(margin.values()), 'smallest doubled gaps', sorted(margin.items())[:5])
    print('Minimum gap suffixes', triples, 'largest ratio', closest)


def graph():
    with (ROOT/'ternary/orders/automaton.txt').open() as data:
        root = int(next(data))
        table = [tuple(map(int, line.split())) for line in data]
    states = {(root,2)}
    queue = list(states)
    for v,q in queue:
        for digit,u in enumerate(table[v][1:]):
            scale = (min(table[table[u][2]][0],table[table[u][3]][0]) if digit else
                     2*min(table[v][0],table[u][0]))
            if (u,scale) not in states:
                queue.append((u,scale))
                states.add((u,scale))
    for limit in (80,108):
        c = Counter()
        for v,q in states:
            if q > limit:
                continue
            for a,b,h in product(range(1,4), repeat=3):
                x = table[table[table[table[v][a]][b]][h]][0]
                if x == 244:
                    c['overflow'] += 1
                else:
                    assert 9*q-2*x >= 6
                    c['exact'] += 1
        print('Graph triple tests through',limit,c)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    graph()
    scalar()
    if len(sys.argv) == 2:
        orders = {}
        with open(sys.argv[1]) as data:
            for line in data:
                w, x, coeffs = line.split()
                assert 0 < int(x) <= 3**(len(coeffs)-1)
                orders[w.strip('-')] = int(x)
        length = max(map(len,orders))
        assert len(orders) == (3**(length+1)-1)//2
        audit(orders, length)
