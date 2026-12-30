"""Collect the two ordinary resonances. Check the early cases on orders."""
from collections import Counter, defaultdict
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, 'research/chapter16/census13')
from check import load


def select(atlas, n):
    jobs = defaultdict(list)
    census = Counter()
    for i, (m, h, p, q) in enumerate(atlas[n]):
        if not i%3 or not i//3%3 or h < 2*m:
            continue
        j = max(p, q) if h == 2*m else h
        assert j > 2*m
        if 3*j == 7*m or 2*j == 5*m:
            jobs[64*((4*m+63)//64)].append(i)
            census['measure'] += 1
        else:
            assert j < 3*m or (i//9%3 and not i//27%3)
            census['early'] += 1
    return jobs, census


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 4:
        raise SystemExit('Use python3 -B ordinary.py ATLAS_DIRECTORY JETS N with assertions')
    n = int(sys.argv[3])
    assert n in (12, 13)
    atlas = load(Path(sys.argv[1]), n)
    jobs, census = select(atlas, n)
    print('census', sorted(census.items()))
    for cap, indices in sorted(jobs.items()):
        data = f'{n} {cap} {len(indices)}\n' + ' '.join(map(str, indices)) + '\n'
        rows = subprocess.check_output([sys.argv[2]], input=data, text=True).splitlines()
        for i, line in zip(indices, rows, strict=True):
            index, m, h, a, b = line.split()
            assert int(index) == i and (int(m), int(h)) == atlas[n][i][:2]
            assert int(m)+len(a) == int(h)+len(b) == cap
            print(line)
