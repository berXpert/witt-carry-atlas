"""Recheck certificates and independently recompute actual words with direct.cpp."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from subprocess import check_output
from classify import Classifier, F, word

targets = [(6,7,8,8), (2,9,10,9), (1,2,8,8), (1,6,12,10),
           (2,7,10,8), (1,2,14,11), (2,7,10,11)]
extra = [(2,7,16), (2,9,18), (1,2,16), (1,2,18), (3,6,16)]


def signed(d, c):
    return str(d)+('+' if c == 1 else '-')


def audit(args):
    triples = list(combinations(range(1, 15), 3))
    if args.targets:
        triples.extend(extra)
    cases = [(i,j,h,k) for k in range(2, 9) for i,j,h in combinations(range(1, 2*k+1), 3)]
    if args.targets:
        cases.extend(t for t in targets if t not in cases)
    data = {}
    if args.raw:
        for line in args.raw.read_text().splitlines():
            w = line.split()[0]
            assert w not in data
            data[w] = line

    def evaluate(t):
        i,j,h,k = t
        w, cap = word(k,i,j,h), 6*3**k
        if args.raw:
            row = data[w]
        else:
            row = check_output([args.direct], input=f'{w} {cap}\n', text=True).strip()
        actual, limit, a, b, r = row.split()
        assert (actual, int(limit)) == (w, cap) and r[-1] in '+-'
        if k == (h+1)//2:
            expected = C.exact(k,i,j,h)
        else:
            expected = tails[i,j,h].at(k)
        assert signed(*expected) == r, (t, expected, row)
        return row

    C = Classifier(args.centered)
    with ThreadPoolExecutor(args.workers) as pool:
        tails = dict(zip(triples, pool.map(lambda t: C.certify(*t), triples)))
        table = ['i,j,h,k0,M,r,sign,c,first_R']
        counts = Counter()
        for (i,j,h), tail in tails.items():
            if h <= 14:
                counts[tail.r,tail.s,tail.c] += 1
            first = signed(*tail.at(tail.k0))
            table.append(f'{i},{j},{h},{tail.k0},{tail.scale},{tail.r},{tail.s},{tail.c},{first}')
            if h == j+1 and h % 2 == 0:
                u, v = i//2, j//2
                positive = i%2 == 0 and u%3 != 2 and (
                    (v == u and u%3 == 0) or (v > u and (v-u)%3 == 0))
                assert (tail.r,tail.s) == (5, 1 if positive else -1)
                assert tail.at(tail.k0+3) == (411*tail.scale,tail.s)
            for k in range(tail.k0, 41):
                d, c = tail.at(k)
                assert d % 2 == 0 and 4*3**(k-1) <= d < 6*3**k
        print('Certified through h=14', sum(counts.values()), 'plus', len(tails)-sum(counts.values()))
        print('r,sign,c,count')
        for (r,s,c), count in sorted(counts.items()):
            print(f'{r},{s},{c},{count}')
        txt = '\n'.join(table)+'\n'
        if args.table:
            args.table.write_text(txt)
        print('Table SHA256', sha256(txt.encode()).hexdigest(), flush=True)
        out = list(pool.map(evaluate, cases))
    for k in range(2, 9):
        rows = [row for row,t in zip(out, cases) if t[3] == k]
        ratios = [F(int(row.split()[-1][:-1]),3**k) for row in rows]
        print(f'k={k} count={len(rows)} cap={6*3**k} min={min(ratios)} max={max(ratios)}',
              'positive', sum(row.endswith('+') for row in rows),
              'B differs from R', sum(row.split()[-1] != row.split()[-2] for row in rows))
    if args.targets:
        for t in targets:
            print(t,out[cases.index(t)])
    print('Direct matches',len(out),'including',
          sum(k==(h+1)//2 for _,_,h,k in cases),'initial readouts')
    print('Direct SHA256',sha256(('\n'.join(out)+'\n').encode()).hexdigest())


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('centered')
    parser.add_argument('direct')
    parser.add_argument('--workers', type=int, default=2)
    parser.add_argument('--raw', type=Path, help='reuse direct.cpp rows, one per distinct word')
    parser.add_argument('--targets', action='store_true')
    parser.add_argument('--table', type=Path)
    audit(parser.parse_args())
