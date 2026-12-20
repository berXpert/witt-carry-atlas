"""Audit a power_tree stream, or run just the graph and small ghost checks."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ternary" / "pairs"))
from ghost import responses, order


def graph():
    with (ROOT / 'ternary/orders/automaton.txt').open() as f:
        root = int(next(f))
        table = [tuple(map(int, line.split())) for line in f]

    def step(v, digit):
        d, zero, one, two = table[v]
        u = (zero, one, two)[digit]
        a, _, b, c = table[u]
        return u, (2*min(d, a) if digit == 0 else min(table[b][0], table[c][0]))

    # A zero-ending vertex needs its incoming edge to determine Q.
    states = {(root, 2): ""}
    queue = list(states)
    for v, q in queue:
        for digit in range(3):
            child = step(v, digit)
            if child not in states:
                states[child] = states[v, q]+str(digit)
                queue.append(child)
    assert len({v for v, q in states}) == len(table)
    print("Graph states with Q:", len(states))
    for length, limit in [(2, 81), (3, 54)]:
        best, count = (0,), 0
        for (v, q), w in states.items():
            if q > limit:
                continue
            for tail in product(range(3), repeat=length):
                u = v
                for b in tail:
                    u, value = step(u, b)
                if length == 3:
                    value = table[u][0]
                    assert 2*value < 9*q
                else:
                    assert value <= 3*q
                # A passing value is below every relevant overflow sentinel.
                count += 1
                best = max(best, (Fraction(value, q), w, tail, value, q))
        print("Local graph check", length, count, best)

    # The next r digits follow the source. Start at x_0 or read a unit.
    best = [v[0] for v in table]
    for r in range(1, 9):
        best = [max(best[j] for j in row[1:]) for row in table]
        if r in (4, 6, 8):
            h = 3**(r//2+1)
            by_order = Counter()
            for d, _, a, b in table:
                if h*d <= 243:
                    by_order[d] = max(by_order[d], best[a], best[b])
                    assert by_order[d] < h*d
            assert best[root] < h
            print("Source degree, initial maximum, unit maxima:", h, best[root], dict(sorted(by_order.items())))


def small():
    for w in ("1011", "1021", "1022", "211111", "211112", "211110"):
        a = list(responses(w, 81))[-2]
        print(w, order(a), a[27], a[81])


def scan(file):
    with (ROOT / 'ternary/orders/automaton.txt').open() as f:
        root = int(next(f))
        table = [tuple(map(int, line.split())) for line in f]
    vertices = [root]
    counts = defaultdict(Counter)
    initial = defaultdict(Counter)
    path, orders = [b"1"], {}
    minimum = [1]
    tested = 0
    best = (0,)
    for line in file:
        w, d, a = line.split()
        w = w.strip(b'-')
        d, n = int(d), len(w)
        cap = 3**(len(a)-1)
        assert d <= cap and n < len(path) and w not in orders
        if n:
            assert w[:-1] in orders and previous.startswith(w[:-1])
            vertices[n:] = [table[vertices[n-1]][w[-1]-48+1]]
        previous = w
        assert table[vertices[n]][0] == min(d,244), w
        path[n+1:] = [a]
        minimum[n+1:] = [d]
        orders[w] = d
        net, active = Counter(), set()
        for s in range(2, n//2+1):
            i = n-2*s
            if i and w[i-1] == 48:
                continue
            h = 3**(s+1)
            threshold = h*minimum[i]
            assert d < threshold, (w, i, d, threshold)
            tested += 1
            best = max(best, (Fraction(d, threshold), w, i, d, threshold))
            if not i and h <= cap:
                initial[h][a[s+1]-48] += 1
            for k in range(s+1, len(a)):
                j = k-s-1
                if j < len(path[i]) and path[i][j] != 48:
                    active.add(k)
                    net[k] += path[i][j]-48
        for k in active:
            coeff = net[k] % 3
            output = a[k]-48
            kind = ("internal" if not coeff else "zero" if not output else
                    "same" if output == coeff else "changed")
            counts[3**k][kind] += 1
        if n <= 3 or w in (b'1011', b'1022', b'21112221', b'202020202111', b'222222222222'):
            row = next(r for j, r in enumerate(responses(w.decode(), cap)) if j == n)
            assert order(row) == d
            assert all(row[3**k] == c-48 for k, c in enumerate(a))
    depth = max(map(len, orders))
    assert len(orders) == (3**(depth+1)-1)//2
    print("Words, maximum order, source tests, closest:", len(orders), max(orders.values()), tested, best)
    for h in sorted(counts):
        print(h, "initial", dict(initial[h]), "all", dict(counts[h]))
    def scale(w):
        if not w:
            return 2
        if w.endswith(b'0'):
            return 2*min(orders[w[:-1]], orders[w])
        return min(orders[w+b'1'], orders[w+b'2'])
    tight, checked = (0,), Counter()
    for w, d in orders.items():
        n = len(w)
        if 2 <= n < depth:
            assert scale(w) <= 3*scale(w[:-2]), w
            checked[2] += 1
        if n >= 3:
            q = scale(w[:-3])
            assert 2*d < 9*q, (w,d,q)
            tight = max(tight, (Fraction(d, q), w, d, q))
            checked[3] += 1
    print("Local tests, largest d/Q:", checked, tight)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    graph()
    small()
    if len(sys.argv) == 2:
        with open(sys.argv[1], "rb") as data:
            scan(data)
