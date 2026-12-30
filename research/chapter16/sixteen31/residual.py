"""Measure each full delayed word that reaches the first strict cutoff."""
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
import sys

sys.path[:0] = ['research/chapter16/census13','exploration']
from flags import word
from two_units import first, ghosts


def measure(job):
    w,m = job
    (series,), = ghosts(sys.argv[1], [(w, 9*m-1, 1)])
    k,sign = first(series)
    assert 8*m <= k < 9*m
    return w,k,m,sign


def main():
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit('Use python3 -B residual.py GHOST JOBS with assertions')
    seen = set()
    rows = []
    for row in sys.stdin:
        z,m,a,b,c = map(int,row.split())
        w = word(14,z)+str(a)+str(b)+str(c)
        assert w not in seen
        seen.add(w)
        rows.append((w,m))
    with ThreadPoolExecutor(int(sys.argv[2])) as pool:
        for w,k,m,b in pool.map(measure,rows):
            print(w,k,m,b,flush=True)


if __name__ == '__main__':
    main()
