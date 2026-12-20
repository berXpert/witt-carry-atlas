"""Emit untrusted full row witnesses. Run from the repository root with Python 3."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'exploration'))
from coverage08 import Machine, build, verify


def witnesses(k):
    machine = Machine(k)
    table = build(machine)
    if k == 5 and table != json.loads((ROOT / 'exploration/coverage05.json').read_text()):
        raise ValueError('degree-five graph differs from handoff')
    words = verify(machine, table)
    scale = 3**machine.length
    base = 3*scale
    factor, rem = divmod(scale, machine.s)
    if rem:
        raise ArithmeticError('incompatible scales')
    states = {0: machine.root}
    data = []
    for i in words:
        for target, child in zip(table[i][2:], machine.step(states[i])):
            if states.setdefault(target, child) != child:
                raise ValueError('inconsistent state')
    for i, entry in enumerate(table):
        cells = [x*factor for row in states[i] for x in row]
        packed = sum(x*base**j for j, x in enumerate(cells))
        data.append((*entry, packed))
    return data


def emit(k):
    rows = ',\n   '.join(map(str, witnesses(k)))
    return f"""def table{k} (i : ℕ) : Vertex :=
  [{rows}].getD i (0,0,0,0,0,0)"""


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='compare with committed literals')
    parser.add_argument('degrees', nargs='*', type=int)
    args = parser.parse_args()
    for degree in args.degrees or ([5, 13, 15] if args.check else [5]):
        data = emit(degree)
        if args.check:
            module = 'SmallCoverage' if degree == 5 else f'Coverage{degree}'
            source = ROOT / 'lean/WittCarryAtlas/Ternary' / f'{module}.lean'
            if data not in source.read_text():
                raise ValueError(f'witnesses differ in {module}')
            print(f'K={degree}: row literals match {module}')
        else:
            print(data)
