"""Replay from atlas1..13 and independently compute both linear combinations."""
from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path
import subprocess
import sys
from tempfile import TemporaryDirectory


def linear(scan, tmp):
    # Reuse the exact adaptive ghost scan with A in place of A².
    source = scan.read_text()
    for old, new in [('P q=power(a,2,3);', 'P q=a;'),
                     ('min(2*d,e)', 'min(d,e)'), ('if(2*d==e)', 'if(d==e)')]:
        assert source.count(old) == 1
        source = source.replace(old, new)
    (tmp/'linear.cpp').write_text(source)
    subprocess.run(['g++', '-std=c++17', '-O3', str(tmp/'linear.cpp'),
                    '-lgmpxx', '-lgmp', '-o', str(tmp/'linear')], check=True)
    for n in range(4, 11):
        rows = subprocess.check_output([str(tmp/'linear'), str(n)]).splitlines()
        for ds, line in zip(product('012', repeat=n), rows, strict=True):
            yield ''.join(ds), tuple(map(int, line.split()))


def opposite(r):
    return '2' if r == '1' else '1'


def predictions(t, aux, windows):
    for w, (d, e, p, q) in list(t.items())[1:]:
        if p == q or max(p, q) != 3*d:
            continue
        x, y, z = windows(w, t)
        assert e == 2*d and x > 3*d and y >= 9*d and z >= 12*d
        v = w[:-2]
        D = t[v][0]
        x, y, z = windows(v, t)
        assert w[-2] == '0' and t[v][1] >= 2*D and d == 2*D
        assert x > 3*D and y >= 8*D and z >= 12*D
        b = '1' if p > q else '2'
        a = opposite(b)
        E, J, k, h = aux[w+b]
        assert E == J == min(k, h) == 3*d < max(k, h) < 4*d
        case = 'sum' if h > 3*d else 'difference'

        def job(suffix, small, large, delayed, group):
            pair = (large, small) if delayed == '1' else (small, large)
            return case, group, w+suffix, pair

        yield job('0'+a+'0'+b, 8*d, 15*d, b, '0a0b')
        for s in '12':
            yield job(b+'00'+s, 4*h, 2*h+9*d, s, 'b00s')
            for r in '12':
                yield job(b+'0'+r+s, 18*d, 9*d+3*k, opposite(r), 'b0rs')


def main(folder, chapter):
    windows = run_path(str(chapter/'multipliers/check.py'))['windows']
    with TemporaryDirectory() as tmp:
        aux = dict(linear(chapter/'ancestry/scan.cpp', Path(tmp)))
    t = {'': (1,)}
    for n in range(1, 10):
        with (folder/f'atlas{n}').open() as f:
            for ds, line in zip(product('012', repeat=n), f, strict=True):
                t[''.join(ds)] = tuple(map(int, line.split()))
    jobs = list(predictions(t, aux, windows))
    for n in range(10, 14):
        want = {int(w, 3): w for _, _, w, _ in jobs if len(w) == n}
        with (folder/f'atlas{n}').open() as f:
            for i, line in enumerate(f):
                if i in want:
                    t[want[i]] = tuple(map(int, line.split()))
    count = Counter()
    for case, group, w, pair in jobs:
        assert t[w][2:] == pair, (w, pair, t[w])
        count[case, group] += 1
    for key in sorted(count):
        print(*key, count[key])
    assert len(jobs) == 10654


if __name__ == '__main__':
    main(Path(sys.argv[1]), Path(__file__).resolve().parents[1])
