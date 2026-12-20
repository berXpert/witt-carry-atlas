"""Signed b0 insertion experiment. Use fast_suffix.cpp for genuine integer ghosts."""
from argparse import ArgumentParser
from collections import Counter
from itertools import product
import subprocess

from overflow08 import projected, require


def graph():
    root, rows = projected(243)
    endings = {root} | {row[1] for row in rows}

    def depth(i, w):
        for c in w:
            i = rows[i][1+int(c)]
        return rows[i][0]

    counts = Counter()
    for i in endings:
        for b in '12':
            t = depth(i, b+b+'0')
            value = depth(i, b+'0'+b+b+'0')
            require(value == min(244, 3*t, 8*depth(i, '')+t), i, b)
            counts['clipped' if value == 244 else 'exact'] += 1
    print('degree 243 graph', dict(counts))


def ghosts(exe, words):
    """Independently locate each first nonzero coefficient, doubling on overflow."""
    out = {}
    cap = 64
    pending = sorted(words)
    while pending:
        require(cap < 65536, 'still overflow', pending[:1])
        payload = ''.join(f'{w or "-"} {cap} 1\n' for w in pending)
        lines = subprocess.run([exe], input=payload, text=True, check=True,
                               stdout=subprocess.PIPE).stdout.split()
        require(len(lines) == len(pending))
        for w, row in zip(pending, lines):
            require(len(row) == cap+1 and set(row) <= set('012'), w)
            n = len(row)-len(row.lstrip('0'))
            if n <= cap:
                out[w] = (n, int(row[n]))
        pending = [w for w in pending if w not in out]
        cap *= 2
    return out


def experiment(exe, length):
    def prefixes(n):
        if n == 0:
            yield ''
        else:
            for w in product('012', repeat=n-1):
                yield ''.join(w)+'0'

    counts = Counter()
    examples = {}
    for n in range(length+1):
        requests = {}
        for z in prefixes(n):
            for b in '12':
                requests[z, b] = (z, z+b+b+'0', z+b+'0'+b+b+'0')
        data = ghosts(exe, {w for triple in requests.values() for w in triple})
        for key, (z, x, y) in requests.items():
            m, _ = data[z]
            t, c = data[x]
            expected = min(3*t, 8*m+t), (3-c if t == 4*m else c)
            require(data[y] == expected, key, m, data[x], data[y], expected)
            case = 'below' if t < 4*m else 'above' if t > 4*m else 'equal'
            counts[case] += 1
            examples.setdefault(case, (key, m, data[x], data[y]))
    print('signed insertions', sum(counts.values()), dict(counts), examples)
    # A unit-ending prefix is a negative control.
    outside = ghosts(exe, ['12', '12220', '1220220'])
    require([outside[w][0] for w in ('12', '12220', '1220220')] == [4, 15, 39])
    print('outside domain', outside)


def chain(exe, n):
    cases = {((b+'0')*i, b): 2**i for b in '12' for i in range(n+1)}
    words = {w for z, b in cases for w in (z, z+b+b+'0')}
    data = ghosts(exe, words)
    for (z, b), m in cases.items():
        require(data[z][0] == m and data[z+b+b+'0'][0] == 8*m-3, z, b, data[z+b+b+'0'])
    print('both chains through index', n, 'last order', 8*2**n-3)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--ghost', help='compiled exploration/fast_suffix.cpp')
    parser.add_argument('--length', default=7, type=int, choices=range(1, 11))
    args = parser.parse_args()
    graph()
    if args.ghost:
        experiment(args.ghost, args.length)
        chain(args.ghost, 10)
