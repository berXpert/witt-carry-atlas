"""Collect exact A,B jets of the four precursor classes."""
from collections import defaultdict
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, 'research/chapter16/census13')
from check import load


def select(atlas):
    jobs = defaultdict(list)
    for n in range(1,14):
        for i, (x, h, _, _) in enumerate(atlas[n]):
            if not i%3:
                continue
            if 3*h == 4*x:
                kind, cap = 'boundary', 5*x//3
            elif 9*h == 11*x:
                kind, cap = 'eleven', 2*x
            elif n < 13 and h == x:
                y = atlas[n+1][3*i][0]
                if x == y:
                    kind, cap = 'equal', 4*x//3
                elif 8*y == 9*x:
                    kind, cap = 'rise', 2*y
                else:
                    continue
            else:
                continue
            jobs[n, kind, 64*((cap+63)//64)].append(i)
    return jobs


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit('Use python3 -B survey.py ATLAS_DIRECTORY JETS with assertions')
    atlas = load(Path(sys.argv[1]), 13)
    for (n, kind, cap), indices in sorted(select(atlas).items()):
        data = f'{n} {cap} {len(indices)}\n' + ' '.join(map(str, indices)) + '\n'
        rows = subprocess.check_output([sys.argv[2]], input=data, text=True).splitlines()
        for i, line in zip(indices, rows, strict=True):
            index, x, h, a, b = line.split()
            assert int(index) == i and (int(x),int(h)) == atlas[n][i][:2]
            assert int(x)+len(a) == int(h)+len(b) == cap
            print(n, kind, line)
