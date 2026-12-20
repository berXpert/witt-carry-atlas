"""Test the 07 first-exception shape using only the stored first-order graph."""
from collections import defaultdict
from pathlib import Path
from argparse import ArgumentParser
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def require(test, *msg):
    if not test:
        raise ValueError(msg)


def projected(k):
    """Re-minimize on first orders alone. Root is specified on line one."""
    require(164 <= k <= 243, k)
    with (ROOT/'ternary/orders/automaton.txt').open() as f:
        root = int(next(f))
        rows = [tuple(map(int, line.split())) for line in f]
    labels = [min(k+1, row[0]) for row in rows]
    classes = labels
    while True:
        ids = {}
        new = []
        for d, (_, z, x, y) in zip(labels, rows):
            sig = (d, classes[z], classes[x], classes[y])
            new.append(ids.setdefault(sig, len(ids)))
        if new == classes:
            return new[root], list(ids)
        classes = new


def audit(k, samples):
    root, rows = projected(k)
    pred = defaultdict(list)
    words = {root: ''}
    units = {}
    queue = [root]
    for i in queue:
        for b, j in enumerate(rows[i][1:]):
            pred[j].append((i, str(b)))
            w = words[i]+str(b)
            if b:
                units.setdefault(j, w)
            if j not in words:
                words[j] = w
                queue.append(j)
    require(len(words) == len(rows))

    def d(i):
        return rows[i][0]

    def follow(i, w):
        for c in w:
            i = rows[i][1+int(c)]
        return i

    # A first exception of depth <252 would require p even, 0<p<84.
    # Group by the stem state, retaining p even when its triple overflows.
    stems, unresolved = set(), set()
    for i in units:
        p = d(i)
        if p % 2 or p >= 84:
            continue
        for j in rows[i][-2:]:
            if d(j) != min(3*p, k+1):
                continue
            stems.add((j, p))
            t = d(rows[j][1])
            if t > k or 2*t >= 9*p:
                unresolved.add((j, p))

    paths = {(i, p, '') for i, p in unresolved}
    for _ in range(5):
        require(all(i != root for i, _, _ in paths), 'short path')
        paths = {(j, p, b+w) for i, p, w in paths for j, b in pred[i]}
    bad = {w for i, p, w in paths if w not in ('01011', '02022') or p != 4*d(i)}
    if bad:
        print(f'K={k} five-digit test fails with {len(bad)} incompatible suffixes')
        return False

    groups = defaultdict(set)
    bounds = {}
    for i, p, w in paths:
        # Include every zero predecessor, even if i is itself unit-accessible.
        # One shortest word per (vertex, gap class) is only for ghost spot checks.
        todo = [(i, 1)]
        seen = set()
        for j, g in todo:
            key = j, min(g, 2)
            if key in seen:
                continue
            seen.add(key)
            require(j != root, 'all-zero prefix')
            todo.extend((l, g+1) for l, b in pred[j] if b == '0')
            if j not in units:
                continue
            m = d(j)
            require(4*m == p, m, p)
            n = min(d(l) for l in rows[j][-2:])  # min(e,2m)
            require(n <= 2*m <= k, m, n)
            b = w[1]
            z = follow(j, '0'*g)
            require(d(z) == m, j, g)
            t = d(follow(z, b+b+'0'))
            require(t <= k, 'short probe overflow')
            if g >= 2:
                require(5*n >= 6*m, m, n)
                group, limit = 'long', 5*m
                require(t <= limit, m, t)
            elif n == 2*m:
                group, limit = 'high', 8*m
                require(t < limit, m, t)
            else:
                require((m, n) in {(20, 30), (20, 36)}, m, n)
                group, limit = f'low {n}/{m}', 9*n-8*m
                require(t < limit, m, t)
            predicted = 8*m+t
            require(predicted > k and 2*predicted < 9*p, m, t)
            groups[group].add((m, t))
            bounds.setdefault(3*p, set()).add(predicted)
            word = units[j]+'0'*g+b+'0'+b+b+'0'
            require(d(follow(root, word)) > k, word)
            require(samples.setdefault(word, predicted) == predicted, word)
    print(f'K={k} states={len(rows)} stems={len(stems)} unresolved={len(unresolved)} '
          f'paths={len(paths)}')
    print('short probes', {g: sorted(groups[g]) for g in sorted(groups)})
    print('conditional full orders', {h: sorted(bounds[h]) for h in sorted(bounds)})
    return True


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--ghost', help='optional compiled exploration/fast_suffix.cpp')
    args = parser.parse_args()
    samples = {}
    require(not audit(239, {}))
    for k in (240, 243):
        require(audit(k, samples))
    print('distinct sample words', len(samples))
    if args.ghost:
        words = sorted(samples)
        payload = ''.join(f'{w} 320 1\n' for w in words)
        lines = subprocess.run([args.ghost], input=payload, text=True,
                               stdout=subprocess.PIPE, check=True).stdout.split()
        require(len(lines) == len(words))
        for w, row in zip(words, lines):
            require(len(row) == 321 and set(row) <= set('012'), w)
            require(len(row)-len(row.lstrip('0')) == samples[w], w, samples[w])
        print('independent ghost samples passed', len(words))


if __name__ == '__main__':
    main()
