"""Translate raw GP rows into sparse Lean expressions. Keep scaling explicit."""
from ast import literal_eval
from pathlib import Path
import sys


def matrix(line):
    return [literal_eval('[' + row + ']') for row in line[1:-1].split('; ')]


def block(name, rows, scales):
    n = len(rows[0])
    print(f'def {name} (x : Vec (Fin {n})) : Vec (Fin {len(rows)})')
    for i, (row, scale) in enumerate(zip(rows, scales)):
        assert len(row) == n and scale in (1, 2) and set(row) <= {0, 1, 2}
        expr = '0' + ''.join((' + ' if v == 1 else ' - ') + f'x {j}'
                             for j, v in enumerate(row) if v)
        if scale == 2:
            expr = f'0 - ({expr})'
        print(f'  | {i} => {expr}')
    print()


lines = Path(sys.argv[1]).read_text().splitlines()
prefix = Path('research/signed/retention/replay.txt').read_text().splitlines()
assert lines[:-4] == prefix
print('import Lift\n\nnamespace Chapter14.Matrix\nopen Projection\n')
for i, tag in enumerate(('17306', '12334')):
    m = matrix(lines[-4 + 2*i].split(tag + ' M ')[1])
    s, rest = lines[-3 + 2*i].split('scale ')[1].split(' inv ')
    t = matrix(rest.split(' S ')[0])
    d = literal_eval(s)
    assert len(d) == len(m) == 10 and all(len(row) == 10 for row in m)
    assert len(t) == 6 and all(len(row) == 6 for row in t)
    if i == 0:
        first = (m, d, t)
        block('U', [r[:6] for r in m[:6]], d[:6])
        block('T', t, [1]*6)
    else:
        old, od, ot = first
        assert [r[:6] for r in old[:6]] == [r[:6] for r in m[:6]]
        assert d[:6] == od[:6] and t == ot
    block('C' + tag, [r[6:] for r in m[:6]], d[:6])
    block('D' + tag, [r[:6] for r in m[6:]], d[6:])
    block('W' + tag, [r[6:] for r in m[6:]], d[6:])
print('end Chapter14.Matrix')
