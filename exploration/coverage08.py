"""Full scaled difference rows with no minimization, through inclusive degree K."""
from math import comb
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def weight(j):
    if not j:
        return 1
    return (2 if j % 2 else 4) * 3 ** ((j-1)//2)


class Machine:
    def __init__(self, k):
        if k < 1:
            raise ValueError(k)
        self.k = k
        s = 1
        while 3*s <= k:
            s *= 3
        self.s, self.mod = s, 3*s
        self.length = next(j for j in range(k+2) if weight(j) > k)
        self.zero = (0,)*(k+1)

        def scalar(j, b, i):
            n = 3**j
            if i > n:
                return 0
            a, rem = divmod(s*comb(n, i), n)
            if rem:
                raise ArithmeticError((j, i))
            return a*b**(n-i)

        def row(j, b):
            return (0,) + tuple((scalar(j+1, b, i)-scalar(j, b, i)) % self.mod
                                for i in range(1, k+1))
        self.delta = tuple(tuple(row(j, b) for j in range(self.length))
                           for b in (0, 1, -1))
        self.root = self.subtract(self.delta[0], self.delta[1])

    def subtract(self, a, b):
        return tuple(tuple((x-y) % self.mod for x, y in zip(u, v))
                     for u, v in zip(a, b))

    def lift(self, a):
        if a[0] or any(x % self.s for x in a):
            raise ArithmeticError(a)
        return tuple(x//self.s for x in a)

    @lru_cache(maxsize=8192)
    def correction(self, u):
        support = [(i, x) for i, x in enumerate(u) if x]
        z = [[[0]*(self.k+1) for _ in block] for block in self.delta]
        power = support
        for h in range(1, self.k+1):
            if not power:
                break
            for block, dest in zip(self.delta, z):
                for row, out in zip(block, dest):
                    c = row[h]
                    if c:
                        for i, x in power:
                            out[i] += c*x
            temp = {}
            for i, x in power:
                for j, y in support:
                    if i+j > self.k:
                        break
                    temp[i+j] = temp.get(i+j, 0) + x*y
            power = [(i, v % self.mod) for i, v in temp.items() if v % self.mod]
        return z

    def step(self, a):
        shifted = a[1:] + (self.zero,)
        return tuple(self.subtract(shifted, block)
                     for block in self.correction(self.lift(a[0])))

    def labels(self, a, children):
        def order(row):
            return next((i for i, x in enumerate(self.lift(row)) if x), self.k+1)
        # A(w0) - A(w) = B(w) in F_3[X].
        return order(a[0]), order(tuple((y-x) % self.mod
                                        for x, y in zip(a[0], children[0][0])))


def build(m):
    states = [m.root]
    index = {m.root: 0}
    table = []
    for a in states:
        children = m.step(a)
        for b in children:
            if b not in index:
                index[b] = len(states)
                states.append(b)
        table.append([*m.labels(a, children), *(index[b] for b in children)])
    return table


def verify(m, table):
    """Recover a row witness for each vertex. Require exact equality on revisits."""
    if not table:
        raise ValueError("missing root")
    states = {0: m.root}
    words = {0: ""}
    queue = [0]
    for i in queue:
        row = table[i]
        if len(row) != 5 or any(type(x) is not int for x in row):
            raise ValueError(("format", i))
        children = m.step(states[i])
        if m.labels(states[i], children) != tuple(row[:2]):
            raise ValueError(("labels", i))
        for b, (j, c) in enumerate(zip(row[2:], children)):
            if not 0 <= j < len(table):
                raise ValueError(("range", i, b))
            if j in states:
                if states[j] != c:
                    raise ValueError(("edge", i, b))
            else:
                queue.append(j)
                states[j] = c
                words[j] = words[i] + str(b)
    if len(queue) != len(table):
        raise ValueError("unreachable vertex")
    return words


def compare_graph(table, k):
    """Check every continuation by a reachable product, even with different state IDs."""
    path = ROOT / 'ternary/pairs/pairs27.txt'
    if k > 27:
        raise ValueError(k)
    graph = [list(map(int, line.split())) for line in path.read_text().splitlines()]
    queue = [(0, 0)]
    seen = set(queue)
    for i, j in queue:
        if table[i][:2] != [min(k+1, x) for x in graph[j][:2]]:
            raise ValueError(("projection", k, i, j))
        for pair in zip(table[i][2:], graph[j][2:]):
            if pair not in seen:
                seen.add(pair)
                queue.append(pair)
    return len(seen)


def ghost_check(m, table, words):
    """Independent integral ghost equations at every representative, no residual shifts."""
    from runpy import run_path
    responses = run_path(str(ROOT/'ternary/pairs/ghost.py'))['responses']
    for i, w in words.items():
        a, z = list(responses(w, m.k))[-2:]
        b = [(y-x) % 3 for x, y in zip(a, z)]
        def order(v):
            return next((n for n, x in enumerate(v) if x), m.k+1)
        if [order(a), order(b)] != table[i][:2]:
            raise ValueError(("ghost labels", w))


def obstruction(table, k, p):
    """Conservative test on every parent, ignoring safety, tie and ending."""
    if p > k:
        raise ValueError(p)
    for i, (d, _, _, x, y) in enumerate(table):
        if d != p:
            continue
        for j in (x, y):
            if table[j][0] != min(3*p, k+1):
                continue
            t = table[table[j][2]][0]
            if t > k or 2*t >= 9*p:
                return i, j
    return None


def negative_tests(m, table):
    # States 2 and 3 agree in both labels but differ in their full rows.
    if table[2][:2] != table[3][:2]:
        raise ValueError("bad fixture")
    for i, column, value, kind in [(0, 1, 5, 'labels'), (0, 3, 3, 'edge'),
                                   (0, 2, len(table), 'range'), (1, 2, 0, 'edge')]:
        bad = [row[:] for row in table]
        bad[i][column] = value
        try:
            verify(m, bad)
        except ValueError as exc:
            if exc.args[0][0] == kind:
                continue
            raise
        raise ValueError("accepted corrupted certificate")


def main():
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='regenerate the K=5 table')
    parser.add_argument('--extended', action='store_true', help='also check K=27')
    args = parser.parse_args()
    path = ROOT/'exploration/coverage05.json'
    for k, expected, first in [(3, 4, 2), (5, 16, 4), (12, 292, 4), (13, 319, 6),
                               (15, 490, 8)] + ([(27, 8067, 8)] if args.extended else []):
        m = Machine(k)
        table = build(m)
        if k == 5:
            if args.write:
                path.write_text('[\n' + ',\n'.join('  '+json.dumps(x) for x in table) + '\n]\n')
            stored = json.loads(path.read_text())
            if table != stored:
                raise ValueError("regeneration mismatch")
            table = stored
            negative_tests(m, table)
        words = verify(m, table)
        product = compare_graph(table, k)
        ghost_check(m, table, words)
        p = next(p for p in range(2, k+1, 2) if obstruction(table, k, p))
        if (len(table), p) != (expected, first):
            raise ValueError((k, len(table), p))
        returns = [(w, table[table[i][2]][0]) for i, w in words.items()
                   if table[i][0] > k and table[table[i][2]][0] <= k]
        if k == 12 and ('1022', 12) not in returns:
            raise ValueError(returns)
        print(f'K={k} rows={m.length} states={len(table)} edges={3*len(table)} '
              f'product={product} ghost={len(words)} H={3*p} cutoff={9*p} returns={returns}')


if __name__ == '__main__':
    main()
