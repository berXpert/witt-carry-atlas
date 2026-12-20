"""Check even-step orders and counts directly with integer Witt ghosts."""
from argparse import ArgumentParser
from itertools import product
from pathlib import Path
import subprocess


def check(ghost, prefix, d, limit):
    for s in range(limit + 1):
        degree = d * 3**s
        words = [prefix + ''.join(t) for t in product('12', repeat=2*s)]
        queries = ''.join(f"{w} {2*degree} 2\n" for w in words)
        rows = subprocess.check_output([ghost], input=queries, text=True).splitlines()
        assert len(rows) == len(words)
        tied = 0
        for w, line in zip(words, rows):
            a, b = line.split()
            assert len(a) == len(b) == 2*degree+1
            assert int(a[:degree], 3) == 0 and a[degree] != '0', w
            assert int(b[:2*degree], 3) == 0, w
            tied += b[-1] != '0'
        assert 3*tied == 2*4**s + (-2)**s
        print(prefix, s, degree, tied, len(words), flush=True)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('fast_suffix', type=Path)
    args = parser.parse_args()
    print("prefix s order ties total")
    for stem, d, limit in [('1', 2, 5), ('2', 2, 4), ('11001', 10, 3),
                           ('1201102', 36, 2), ('11111', 18, 3)]:
        check(args.fast_suffix.resolve(), stem, d, limit)
