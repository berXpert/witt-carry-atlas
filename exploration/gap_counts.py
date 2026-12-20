"""Unit suffix counts and two-zero tests on the complete depth-12 ghost tree."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
import subprocess


def read_tree(path):
    depth = {}
    with path.open() as src:
        for line in src:
            raw, degree, digits = line.split()
            w = '' if raw == '-' else raw
            assert len(w) <= 12 and not set(w)-set('012') and w not in depth
            assert len(digits) == 8 and 1 <= int(degree) <= 2187
            depth[w] = int(degree)
    assert len(depth) == (3**13-1)//2
    return depth


def words(n):
    for k in range(n+1):
        for w in product('012', repeat=k):
            yield ''.join(w)


def check(depth, exe):
    @lru_cache(None)
    def jumps(w, n):
        if n == 1:
            return sum(depth[w+b] > 2*depth[w] for b in '12')
        return jumps(w+'1', n-1) + jumps(w+'2', n-1)

    checked = 0
    for n in range(2, 9):
        for w in words(8-n):
            assert jumps(w,n+4) == 2*jumps(w,n+2) + 8*jumps(w,n), (w,n)
            checked += 1
    fail = [w for w in words(7) if jumps(w,5) != 2*jumps(w,3)+8*jumps(w,1)]
    assert len(fail) == 14 and fail[0] == '10110'
    print('recurrence checks', checked, 'n=1 failures', len(fail))
    defects = Counter()
    for w in words(6):
        if not w.endswith(('1','2')):
            continue
        v = w+'0'
        defect = jumps(v,5) - 2*jumps(v,3) - 8*jumps(v,1)
        expected = 16-8*jumps(v,1) if depth[v] > depth[w] else 0
        assert defect == expected, (v, defect, expected)
        defects[defect] += 1
    print('one-zero defects', defects)
    assert all(v.endswith(('10','20')) for v in fail)
    assert jumps('10110',1) == jumps('10110',3) == 0 and jumps('10110',5) == 16
    for w in ('110', '1100', '10110', '101100', '120110', '1201100'):
        print(w, [jumps(w,n) for n in range(1,13-len(w))])

    stems = [w for w in words(8) if w.endswith(('1','2'))]
    data = Counter()
    for w in stems:
        d, t, x = (depth[w+'0'*g] for g in range(3))
        vals = sorted(depth[w+'00'+b+b] for b in '12')
        # A rise t>d forces d=e. This classification uses only d and t.
        if 2*t < 3*d:
            assert x == t and vals[0] > 4*t
            kind, tied, high = 'ordinary', 2, 0
        elif 2*t == 3*d:
            assert x == t and vals[0] == 4*t < vals[1]
            kind, tied, high = 'boundary', 1, 0
        else:
            assert 2*x > 3*d and vals == [6*d,6*d]
            kind, tied, high = 'strict', 0, 2
        data[kind] += 1
        data['rises'] += (t>d)
        data['one zero', jumps(w+'0',2)] += 1
        assert jumps(w+'00',1) == int(kind == 'boundary')
        for s in range((8-len(w))//2+1):
            T = (2*4**s+(-2)**s)//3
            H = (2*4**s-2*(-2)**s)//3
            assert jumps(w+'00',2*s+2) == tied*T+high*H, (w,s)
            data['suffix checks'] += 1
    print(data)
    assert data['ordinary'] == len(stems) == 6560 and data['rises'] == 118
    if exe is None:
        return
    # Independently read A and B at w00. The depth bound is inclusive.
    probes = ''.join(f"{w}00 {2*depth[w+'00']} 2\n" for w in stems)
    out = subprocess.check_output([exe.resolve()], input=probes, text=True).splitlines()
    assert len(out) == len(stems)
    for w, line in zip(stems, out):
        a, b = line.split()
        x = depth[w+'00']
        assert len(a) == len(b) == 2*x+1
        assert a[:x] == '0'*x and a[x] != '0'
        assert b == '0'*(2*x+1), w
    print('independent e(w00)>2d(w00) checks', len(stems))


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('tree', type=Path)
    parser.add_argument('--fast-suffix', type=Path)
    args = parser.parse_args()
    check(read_tree(args.tree), args.fast_suffix)
