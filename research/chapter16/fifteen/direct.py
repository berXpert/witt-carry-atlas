"""Rebuild the transfer forecast before checking every predicted discrepancy."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stdout
from pathlib import Path
import io
import os
import subprocess
import sys

sys.path.insert(0, str(Path('research/chapter16/census13').resolve()))
from check import load, solve
from flags import word, cuts

NEG = str.maketrans('12', '21')
SILENT = {'12211102'+a+'0'+b for a in '12' for b in ('122', '211')}


def forecast(atlas, binary, pool):
    with redirect_stdout(io.StringIO()):
        table = load(atlas, 13)
        ties, values, _, _, _ = solve(table, binary, pool, 13)
    expected = {}
    flags = [set(), set()]
    silent = set()
    for i, (m, b, r) in ties.items():
        w = word(13, i)
        v = w.translate(NEG)
        if w > v:
            continue
        j = int(v, 3)
        M, B, R = ties[j]
        assert b+B == 3
        f, g = values[i]
        F, G = values[j]
        if (m, r, f, g) == (M, R, F, G):
            continue
        if (m, r) == (M, R) and max(f, g) <= 7*m:
            silent.add(w)
        for parent, d, beta, u, z in [(w, m, b, f, g), (v, M, B, F, G)]:
            for t in (1, 2):
                child = parent+'0'+str(t)
                p, q = (6*d if beta == t else u), 4*d
                if t == 2:
                    p, q = q, p
                left, right = (14*d, 8*d+z) if beta == t else (8*d+u, 14*d)
                expected[child] = 2*d, p, q, left, right
        for t in '12':
            child = w+'0'+t
            other = child.translate(NEG)
            a, A = (max(expected[s][-2:]) for s in [child, other])
            if a != A:
                flags[0].update((child, other))
            if a*M != A*m:
                flags[1].update((child, other))
    assert len(ties) == 491562 and silent == SILENT
    assert [len(s) for s in flags] == [820, 652] and flags[1] <= flags[0]
    print('parents', len(ties), 'test words', len(expected), 'discrepant', len(flags[0]),
          'controls', len(expected)-len(flags[0]), flush=True)
    return expected, flags


def measure(pool, binary, expected):
    bins = defaultdict(list)
    for w, (m, p, q, f, g) in sorted(expected.items()):
        bins[64*((8*m+63)//64)].append(f'{int(w, 3)} {m} 1\n')
    tasks = [(cap, group[j:j+24]) for cap, group in sorted(bins.items(), reverse=True)
             for j in range(0, len(group), 24)]

    def batch(task):
        cap, rows = task
        data = subprocess.check_output([binary, '15', str(cap), '1'], input=''.join(rows), text=True)
        return [list(map(int, row.split())) for row in data.splitlines()]

    print('caps', min(bins), max(bins), 'batches', len(tasks), flush=True)
    result = {}
    for rows in pool.map(batch, tasks):
        for i, *obs in rows:
            s = word(15, i)
            assert s not in result and tuple(obs) == expected[s], (s, obs, expected[s])
            result[s] = tuple(obs)
    assert result.keys() == expected.keys()
    return result


def summarize(actual, prediction):
    strata = Counter()
    raw, normalized = set(), set()
    missing = []
    for w, (m,p,q,f,g) in sorted(actual.items()):
        v = w.translate(NEG)
        if w>v:
            continue
        M,P,Q,F,G=actual[v]
        assert min(f,g)==7*m < max(f,g) < 8*m
        assert min(F,G)==7*M < max(F,G) < 8*M
        assert (f>g)==(F>G)
        a,A=max(f,g),max(F,G)
        if a!=A:
            raw.update((w,v))
        if a*M!=A*m:
            normalized.update((w,v))
        if w[:13] in SILENT:
            assert a!=A and a*M!=A*m
            missing.append((w,v,a,A))
        strata['F' if f>g else 'G', m==M, a!=A, a*M!=A*m, (p,q)!=(Q,P)]+=1
    assert [raw,normalized]==prediction and len(missing)==8
    print('side equal-depth raw normalized reversal count')
    for key,value in sorted(strata.items()):
        print(key[0], *map(int,key[1:]), value)
    print('four roots')
    for row in missing:
        print(*row)
    def union(left, right):
        # The appended trit tags the output block and distinguishes columns.
        joined = [w+'1' for w in left]+[w+'2' for w in right]
        return cuts(joined, 16)[:14]
    r = cuts(sorted(raw), 15)
    assert r == cuts(sorted(normalized), 15)
    column = union(raw, normalized)
    row = union([w[::-1] for w in raw], [w[::-1] for w in normalized])[::-1]
    print('extra prefix dimensions', *(a-b for a,b in zip(column, r)))
    print('extra suffix dimensions', *(a-b for a,b in zip(row, r)))
    for label,flag in [('raw',raw),('normalized',normalized),('difference',raw-normalized)]:
        print(label, len(flag)//2, *cuts(sorted(flag),15))
    print('maximum observed order', max(max(row[-2:]) for row in actual.values()))


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 4:
        raise SystemExit('Use python3 direct.py ATLAS_DIRECTORY BINARY LEDGER with assertions')
    with ThreadPoolExecutor(int(os.getenv('JOBS', '4'))) as pool:
        expected, prediction = forecast(Path(sys.argv[1]), sys.argv[2], pool)
        actual = measure(pool, sys.argv[2], expected)
    with Path(sys.argv[3]).open('w') as ledger:
        print('word m positive negative F G', file=ledger)
        for w in sorted(actual):
            print(w, *actual[w], file=ledger)
    print('endpoint matches', len(actual))
    summarize(actual, prediction)
