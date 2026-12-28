"""Render exact GP input rows as Lean literals, without modular arithmetic."""
from ast import literal_eval
from pathlib import Path
import sys

lines = Path(sys.argv[1]).read_text().splitlines()
prior = Path('research/chapter14/formal19/replay.txt').read_text().splitlines()


def value(tag, source=lines):
    text, = [line[len(tag):] for line in source if line.startswith(tag)]
    return text


def matrix(name, text):
    print(f'def {name} : List (List Nat) := [')
    rows = [literal_eval('[' + row + ']') for row in text[1:-1].split('; ')]
    print(',\n'.join('  ' + str(row) for row in rows) + ']\n')


print('import Std\n\nnamespace Chapter14.Marked\n')
matrix('marked', value('marked '))
matrix('inverse', value('inverse '))
matrix('observed', value('observed '))
matrix('leading', value('leading block ', prior))
print('def rejected : List Nat :=', literal_eval(value('rejected ')))
print('def radical : List Nat :=', literal_eval(value('rad Mat(')[:-1]))
print('\nend Chapter14.Marked')
