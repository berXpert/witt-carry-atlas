"""Independent finite checks with the original Python integer ghost recursion."""
from csv import DictReader
from pathlib import Path
from runpy import run_path
from multiprocessing import Pool
from argparse import ArgumentParser
from fractions import Fraction

from opposite_stems import ROOTS, seed_check, suffix
from overflow08 import require

HERE = Path(__file__).resolve().parent
responses = run_path(str(HERE.parent/'ternary/pairs/ghost.py'))['responses']


def verify(row):
    v, k, t, sign = row['v'], int(row['k']), int(row['t']), int(row['sign'])
    a, z = list(responses(v, 3*k))[-2:]
    h = [(y-x) % 3 for x, y in zip(a, z)]
    e = 5*k//3
    require(not any(a[:k]) and not any(h[:e]) and a[k]+h[e] == 3, v)
    if v in ROOTS:
        seed_check(''.join(map(str, a)), ''.join(map(str, h)), k, ROOTS[v])
    require(39*k < t < 48*k and row['ratio'] == str(Fraction(t, 6*k)), v)
    for b in (1, 2):
        w = suffix(v, b)
        require(w == row[f'word_b{b}'], w)
        y = list(responses(w, t))[-2]
        require(not any(y[:t]) and y[t] == sign % 3, w)
    return v


if __name__ == '__main__':
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('--jobs', type=int, default=1)
    args = cli.parse_args()
    with (HERE/'opposite_stems.csv').open() as src:
        data = list(DictReader(src))
    with Pool(args.jobs) as pool:
        checked = set(pool.map(verify, data))
    require(len(checked) == len(data) == 32 and checked >= ROOTS.keys())
    print('Python integral ghosts confirmed 16 seed identities and 64 final responses')
