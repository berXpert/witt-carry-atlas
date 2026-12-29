"""Fixed distances, support and orientation, then adaptive replay."""
import ast
from pathlib import Path
import sys

import numpy as np

from adaptive import invariant, obstruction, tree
from inputs_recovery import states

if not __debug__:
    raise RuntimeError('enable assertions')

P = np.array([list(map(int, s)) for s in '110 120 101 011 111 121 102 012'.split()])


def matrix(path):
    lines = Path(path).read_text().splitlines()
    m = np.zeros((675, len(lines[0].split()[1])), dtype=int)
    for line in lines:
        index, row = line.split()
        j = int(index)
        assert 0 <= j < 675 and not m[j].any() and len(row) == m.shape[1]
        assert set(row) <= set('012')
        m[j] = list(map(int, row))
    return m


def original():
    # Read only the two literals, without executing D11's top-level checker.
    module = ast.parse(Path('../review11/check.py').read_text())
    values = {s.targets[0].id: ast.literal_eval(s.value) for s in module.body
              if isinstance(s, ast.Assign) and isinstance(s.targets[0], ast.Name)
              and s.targets[0].id in ('T', 'code')}
    m = np.zeros((675, 8), dtype=int)
    m[values['T'], np.arange(7)] = 1
    m[155::3, 7] = list(map(int, values['code']))
    return m


def encode(a):
    return a @ 3**np.arange(a.shape[1])


def protect(a, d):
    if d == 1:
        return a
    if d == 2:
        return np.c_[a, a.sum(1) % 3]
    return np.c_[a, -a @ P[:a.shape[1]] % 3]


def full_differences(a):
    u, v = np.triu_indices(len(a), 1)
    delta = (a[u] - a[v]) % 3
    return len(set(encode(delta)) | set(encode(-delta % 3))) == 3**a.shape[1] - 1


def fixed(x, reverse):
    ids = np.arange(len(x))
    suffixes = [ids[j::4] for j in range(4)]
    for k in (6, 7, 8):
        h = np.vstack([P[:k], np.eye(3, dtype=int)])
        assert len(set(encode(h)) | set(encode(-h % 3))) == 2*(k+3)
    for name, blocks in [('D11', [ids]), ('global', [ids]),
                         ('trigger2', [ids[ids%4 < 2]]), ('trigger1', [ids[ids%4 >= 2]]),
                         ('suffix', suffixes)]:
        c = original() if name == 'D11' else matrix(name + '.txt')
        y = x @ c % 3
        print(name, 'slots, terms', np.count_nonzero(c.any(1)), np.count_nonzero(c))
        for group in blocks:
            a = y[group]
            assert len(set(encode(a))) == len(group) and full_differences(a)
            u, v = np.triu_indices(len(a), 1)
            for d in (1, 2, 3):
                code = protect(a, d)
                hist = np.bincount(np.count_nonzero(code[u] != code[v], axis=1))
                assert not any(hist[:d]) and hist[d] > 0
                if len(group) == 1024:
                    print('  d', d, hist.tolist())
            print('  size', len(group), 'all nonzero differences present')
        if name == 'D11':
            assert all(full_differences(y[g]) for g in suffixes)
        if name == 'global':
            by = {int(v): i for i, v in enumerate(encode(y))}
            hits = [(i, by[int(v)]) for i, v in enumerate(encode(reverse @ c % 3)) if int(v) in by]
            assert all(i != j for i, j in hits)
            print('marker misroutes', len(hits), hits[0])

    # Apply the same protection to the integrated D12 and D13 matrices.
    sign = [395, 419, 443, 479, 491, 509, 527, 563, 653, 671]
    assert not set(encode(x[:, sign])) & set(encode(reverse[:, sign]))
    for path in ('../review12/forms7.txt', '../review13/seven.txt'):
        c = matrix(path)
        if 'review13' in path:
            assert c[sign].any(1).all()
        a = x @ c % 3
        u, v = np.triu_indices(len(a), 1)
        distances = []
        for d in (1, 2, 3):
            code = protect(a, d)
            distances.append(int(np.count_nonzero(code[u] != code[v], axis=1).min()))
        assert distances == [1, 2, 3]
        print(path, 'slots, terms', np.count_nonzero(c.any(1)), np.count_nonzero(c), distances)


def main(x):
    assert np.all(x[:, 135] == 2) and not x[:, 1:135:2].any()
    reverse = x.copy()
    reverse[:, 1::2] = -reverse[:, 1::2] % 3
    signed = np.vstack([x, reverse])
    assert len(set(encode(signed[:, [485,569,632,638,650,653,665,668,671,674]]))) == 2048
    for j, u, v in [(668,1010,1014), (671,1014,1018), (674,1018,1022)]:
        assert np.flatnonzero(x[u] != x[v]).tolist() == [j]
    fixed(x, reverse)
    obstruction(x)
    invariant(signed)
    tree('feedback9', x, 9, 2, True)
    tree('pure10', x, 10, 1)
    tree('signed10', signed, 10, 2)


if __name__ == '__main__':
    main(states(sys.argv[1]))
