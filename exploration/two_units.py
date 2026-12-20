"""Check the sibling split, order transfer and second threshold by integer ghosts.

Use the full depth-12 tree for the input list and the shorter-word orders.
No coefficient at a power of three is used to infer a leading sign.
"""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path
import subprocess

from insertion_audit import load_tree
from overflow08 import require


def second(d, w):
    """Return min(e,2d)."""
    return min(d[w+'1'], d[w+'2'])


def seeds(d, limit):
    for p, D in d.items():
        if len(p) <= limit and p.endswith(('1', '2')) and 2*second(d, p) == 3*D:
            b = max('12', key=lambda digit: d[p+'1'+digit])
            s = D//2
            require(s % 2 == 0 and d[p[:-1]] == s, p)
            for a in '12':
                require(d[p+a] == 3*s and d[p+a+b] > 6*s, p, a)
            yield p, s, b


def ghosts(exe, requests):
    data = ''.join(f'{w or "-"} {cap} {n}\n' for w, cap, n in requests)
    rows = subprocess.run([exe], input=data, text=True, stdout=subprocess.PIPE,
                          check=True).stdout.splitlines()
    require(len(requests) == len(rows))
    for line, (w, cap, n) in zip(rows, requests):
        cols = line.split()
        require(len(cols) == n and all(len(x) == cap+1 for x in cols), w)
        yield cols


def first(x):
    i = len(x)-len(x.lstrip('0'))
    require(i < len(x), 'overflow', len(x)-1)
    return i, int(x[i])


def scan(exe, batch):
    requests = [(p+a+'0'+b+b+'0', 24*s, 1) for p, s, b in batch for a in '12']
    rows = ghosts(exe, requests)
    out = []
    for p, s, b in batch:
        x, y = next(rows)[0], next(rows)[0]
        j = next(i for i, (u, v) in enumerate(zip(x, y)) if u != v)
        out.append((p, s, b, *first(x), *first(y), j, (int(x[j])-int(y[j])) % 3))
    return out


def collision(x, N, a, b, c, k, sign):
    # Strip the powers X^(2k) and X^(4k), then work through relative degree k.
    def mul(f, g):
        return [sum(f[j]*g[n-j] for j in range(n+1)) % 3 for n in range(k+1)]

    x = x[2*k:]
    x2 = mul(x, x)
    x5 = mul(mul(x2, x2), x)
    x7 = mul(x5, x2)
    nx5 = mul(N, x5)
    for j in range(k+1):
        cube = N[(2*k+j)//3] if (2*k+j) % 3 == 0 else 0
        val = (cube+int(b)*(int(c)-int(a))*x7[j]+int(a)*nx5[j]) % 3
        if val != (sign if j == k else 0):
            return False
    return True


def targeted(d, exe, jobs):
    """Probe the extra collision on parents longer than the full scan."""
    probes = [(v+'0'+i+b, k, i, b) for v, k in d.items()
              if len(v) <= 10 and 9*second(d, v) == 14*k
              for i, b in [('1', '2'), ('2', '1')]]

    def read(item):
        p, k, a, b = item
        (P,), (raw,), (z,), (F,) = ghosts(exe, [
            (p, 5*k, 1), (p[:-1], 3*k, 1), (p[:-2], k, 1), (p+a+b, 15*k, 1)])
        x = list(map(int, raw))
        N = [(int(P[i])-int(b)*sum(x[h]*x[i-h] for h in range(2*k, i-2*k+1))) % 3
             for i in range(4*k, 5*k+1)]
        require(first(P) == (4*k, int(b)) and first(raw)[0] == 2*k, p)
        require(3*(4*k+next(j for j, v in enumerate(N) if v)) == 14*k, p)
        require(not collision(x, N, a, b, b, k, int(z[-1])), p)
        f = first(F)[0]
        require(14*k <= f < 15*k, p, f)
        return Fraction(f, k)

    with ThreadPoolExecutor(jobs) as pool:
        print('14/9 probes by f/k', Counter(pool.map(read, probes)))


def check(d, inputs, records, exe):
    require(len(inputs) == len(records))
    ps = ghosts(exe, [(p, 3*s, 2) for p, s, b in inputs])
    opening = [(p[:-2], s//2) for p, s, b in inputs
               if p[-2] != '0' and not p[:-2].endswith(('1', '2'))]
    zs = ghosts(exe, [(u, k, 1) for u, k in opening])
    xs = ghosts(exe, [(p[:-1], 3*s//2, 1) for p, s, b in inputs
                      if p[-2] != '0' and not p[:-2].endswith(('1', '2'))])
    counts, split, origins = Counter(), Counter(), Counter()
    best = {}
    for (p, s, b), row, (P, Q) in zip(inputs, records, ps):
        require(tuple(row[:3]) == (p, s, b), p)
        t1, c1, t2, c2, j, sign = row[3:]
        require(first(P) == (2*s, int(b)) and first(Q)[0] == 3*s, p)
        require((j, sign) == (19*s, int(b)*int(Q[-1]) % 3), p, j, sign)
        split['early' if t1 < j else 'both' if t1 == t2 else 'one'] += 1
        u = p[:-2]
        special = p[-2] != '0' and not u.endswith(('1', '2'))
        kind = 'opening' if special else 'zero' if p[-2] == '0' else 'units'
        if special:
            k = s//2
            zsign = int(next(zs)[0][-1])
            x = list(map(int, next(xs)[0]))
            require(zsign and not any(x[:2*k]) and x[2*k], p)
            N = [(int(P[i])-int(b)*sum(x[h]*x[i-h] for h in range(2*k, i-2*k+1))) % 3
                 for i in range(4*k, 5*k+1)]
        for a, t, coeff in [('1', t1, c1), ('2', t2, c2)]:
            f = d[p+a+b]
            require(18*s < t < 24*s and coeff in (1, 2), p, a, t)
            best[kind] = max(best.get(kind, (0,)), (Fraction(t, 3*s), p, a, b, s, t, f))
            if not special:
                require(t == 12*s+f, p, a, t, f)
                counts[kind] += 1
                continue
            require(2*d[u] == s, p)
            k = s//2
            if f != 15*k:
                require(t == min(24*k+f, 39*k), p, a, t, f)
            counts['opening ' + ('below' if t < 39*k else 'at' if t == 39*k else 'above')] += 1
            boundary = 3*(4*k+next((j for j, v in enumerate(N) if v), k+1)) == 14*k
            test = p[-1] == a != p[-2] and not any(N[:-1]) and N[-1] == 3-zsign
            if boundary and a != p[-1]:
                test = collision(x, N, a, b, p[-1], k, zsign)
            require(test == (t > 39*k), p, a, t, N)
            if t > 39*k:
                require(f == 15*k, p, a)
                if boundary:
                    origins['14/3 collision'] += 1
                    continue
                require(p[-1] == a != p[-2] and u.endswith('0'), p, a)
                v = u[:-1]
                if v.endswith(('1', '2')):
                    h = second(d, v)
                    require(3*h == (5 if a == b else 4)*k, p, a, h)
                    origins[str(Fraction(h, k))] += 1
                else:
                    g = v[:-1]
                    require(v and a == b and d[g] == second(d, g) == k, p, a)
                    origins['equal without rise'] += 1
    print('parent split', dict(split))
    print('branches', dict(counts))
    print('above threshold at openings', dict(origins))
    print('maxima (t/m, p, a, b, s, t, f)', best)


if __name__ == '__main__':
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('tree', type=Path)
    cli.add_argument('ghost', type=Path)
    cli.add_argument('--length', type=int, choices=range(2, 11), default=8)
    cli.add_argument('--jobs', type=int, default=1)
    cli.add_argument('--targeted', action='store_true', help='run the separate 14/9 scan only')
    args = cli.parse_args()
    if args.targeted:
        targeted(load_tree(args.tree, 11), args.ghost.resolve(), args.jobs)
        raise SystemExit
    tree = load_tree(args.tree, args.length+2)
    inputs = list(seeds(tree, args.length))
    exe = args.ghost.resolve()
    with ThreadPoolExecutor(args.jobs) as pool:
        batches = (inputs[i:i+16] for i in range(0, len(inputs), 16))
        results = [r for batch in pool.map(lambda batch: scan(exe, batch), batches) for r in batch]
    check(tree, inputs, results, exe)
