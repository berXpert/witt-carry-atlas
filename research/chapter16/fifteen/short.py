"""Check the complete short-window filters with a direct scan of opposite signs."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
import sys

from precursor import load, window, run


def inspect(A, n, pool):
    same = Counter()
    opposite = defaultdict(list)
    ties = 0
    for i, (x, h, _, _) in enumerate(A[n]):
        Y, V = A[n+1][3*i][:2]
        for p in (1, 2):
            m, B, g, q = A[n+2][9*i+p]
            if B < 2*m:
                continue
            assert m == 2*Y and Y == x and 3*h >= 4*x
            assert window(A,n,i,1) >= 6*x and window(A,n,i,2) >= 12*x
            r = max(g, q) if B == 2*m else B
            for a in (1, 2):
                if (g, q)[a-1] != 2*m:
                    continue
                ties += 2
                if 3*r == 14*x:
                    c = a if B == 2*m else 3-a
                    k = 81*i+9*p+3*a+(3-a)
                    opposite[64*((18*x+63)//64)].append((k, 6*x, c))
                if r != 5*x or a == p:
                    continue
                assert B == 2*m
                if i%3:
                    assert 3*h == 5*x
                    same['R'] += 1
                else:
                    assert h > 2*x and V >= 3*x
                    d, e = A[n-1][i//3][:2]
                    if V > 3*x:
                        same['later'] += 1
                    else:
                        assert d == e == x and i//3%3
                        same['Z'] += 1
    tasks = [(n+4,cap,3,group[j:j+48]) for cap,group in sorted(opposite.items(),reverse=True)
             for j in range(0,len(group),48)]
    obs = Counter()
    for rows in pool.map(run,tasks):
        obs.update(rows.values())
    assert obs == {-1:sum(map(len, opposite.values()))}
    print(n+4, ties, same['R'], same['Z'], same['later'], sum(obs.values()), sorted(obs.items()),flush=True)


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit('Use python3 short.py ATLAS_DIRECTORY BINARY with assertions')
    A = load(Path(sys.argv[1]),13)
    print('length ties same-R same-Z later opposite direct-offsets')
    with ThreadPoolExecutor(int(os.getenv('JOBS','4'))) as pool:
        for n in (9,10,11):
            inspect(A,n,pool)
