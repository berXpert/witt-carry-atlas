"""Audit insertion_scan output and trace a potential first failure to its source."""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
import subprocess

from overflow08 import require


def load_tree(path, length):
    d = {}
    with path.open() as src:
        for line in src:
            w, m, _ = line.split()
            w = '' if w == '-' else w
            if len(w) <= length:
                require(w not in d and set(w) <= set('012') and 0 < int(m) <= 2187, w)
                d[w] = int(m)
    require(len(d) == (3**(length+1)-1)//2, 'missing prefixes')
    return d


def origin(d, z, b, m, t):
    if len(z) <= 1:
        require(t == 5*m, z)
        return 'base'
    if z.endswith('00'):
        D = d[z[:-2]]
        require(t == min(6*m, 2*m+3*D) or (3*D == 4*m and t > 6*m), z, b)
        if t <= 6*m:
            return 'double zero'
        require(m % 6 == 0, z, b)
        return 'double zero boundary'
    w = z[:-1]
    n = min(d[w+'1'], d[w+'2'])
    require(min(t, 6*m) == min(3*n, 6*m), z, b, m, t, n)
    require((t > 6*m) == (d[w+b] > 2*d[w]), z, b)
    if t <= 6*m:
        return 'single zero'
    p = w[:-1]
    if p and p[-1] != '0':
        require(3*d[p] == 2*m and m % 6 == 0, z, b)
        return 'two units'
    require(m == 2*d[p], z)
    if w[-1] == b:
        return 'repeat'
    require(p and 3*min(d[p[:-1]+a] for a in '12') == 4*d[p] and m % 18 == 0, z)
    return 'opposite'


def check_short_signs(records, exe):
    """Recover short signs from earlier words, without reading the short word again."""
    requests = {}
    cases = []
    for (z, b), (m, t, sign, _, _) in records.items():
        if len(z) < 2 or t > 6*m:
            continue
        for w in ([z[:-2]] if z.endswith('00') else [z, z[:-1]]):
            requests[w] = max(requests.get(w, 0), 2*m)
        cases.append((z, int(b), m, t, sign))
    data = ''.join(f'{w or "-"} {k} 1\n' for w, k in requests.items())
    result = subprocess.run([exe], input=data, stdout=subprocess.PIPE, text=True, check=True)
    rows = dict(zip(requests, result.stdout.split()))
    require(len(rows) == len(requests))
    for z, b, m, t, sign in cases:
        if z.endswith('00'):
            r = rows[z[:-2]]
            old = int(r[(t-2*m)//3]) if (t-2*m)%3 == 0 else 0
            predicted = (old + (b if t == 6*m else 0)) % 3
        else:
            h = t//3
            beta = int(rows[z][h])-int(rows[z[:-1]][h])
            predicted = (beta if t < 6*m else b-beta) % 3
        require(predicted == sign, z, b, m, t, sign, predicted)
    print('short signs from earlier responses', len(cases))


def audit(d, length, path, endpoint_only, ghost):
    regimes, sources, residues = Counter(), Counter(), Counter()
    records = {}
    maximum = (0, 1, '')
    with path.open() as f:
        for line in f:
            raw, b, *vals = line.split()
            require(len(vals) == 8, raw, b)
            z = '' if raw == '-' else raw
            m, t, sign, n, out, error, refined, boundary = map(int, vals)
            require(z in d and (not z or z.endswith('0')) and m == d[z] and b in ('1', '2'), z)
            require((z, b) not in records and sign in (1, 2) and out in (1, 2), z, b)
            require(n == min(3*t, 8*m+t) and out == (3-sign if t == 4*m else sign), z, b)
            require(error > n and t < 8*m, z, b, t, m, n)
            if t >= 6*m:
                require(refined >= 16*m, z, b, refined)
            if t > 6*m:
                require(refined == 16*m, z, b)
                require(boundary == int(b), z, b, boundary)
                residues[b] += 1
            records[z,b] = m,t,sign,n,out
            if endpoint_only:
                continue
            sources[origin(d, z, b, m, t)] += 1
            regimes['below' if t < 4*m else 'tie' if t == 4*m else 'above'] += 1
            if t*maximum[1] > m*maximum[0]:
                maximum = t,m,z+b+b+'0'
    if endpoint_only:
        require(sum(residues.values()) > 0)
        print('signed endpoint', dict(residues))
        return
    if ghost:
        check_short_signs(records, ghost)
    repeats = 0
    for z in d:
        if z and z[-1] != '0':
            continue
        for b in '12':
            m,t,sign,n,out = records[z,b]
            if len(z)+2 <= length:
                require(records[z+b+'0',b][:3] == (2*m, n, out), z, b)
                repeats += 1
    print('signed insertions', len(records), dict(regimes))
    print('sources', dict(sources))
    print('above 6m', sum(t>6*m for m,t,*_ in records.values()),
          'at or above 6m', sum(t>=6*m for m,t,*_ in records.values()))
    print('largest t/m', maximum, 'linked insertions', repeats)
    if residues:
        require(sum(residues.values()) == sum(t > 6*m for m,t,*_ in records.values()))
        print('signed endpoint', dict(residues))


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument('tree', type=Path)
    p.add_argument('--length', type=int, default=10, choices=range(1, 13))
    p.add_argument('--results', type=Path)
    p.add_argument('--ghost', help='optional compiled fast_suffix.cpp for short signs')
    p.add_argument('--endpoint-only', action='store_true', help='check a targeted subset')
    args = p.parse_args()
    d = load_tree(args.tree, args.length)
    if args.results:
        audit(d, args.length, args.results, args.endpoint_only, args.ghost)
    else:
        for z, m in d.items():
            if not z or z[-1] == '0':
                print(z or '-', m)


if __name__ == '__main__':
    main()
