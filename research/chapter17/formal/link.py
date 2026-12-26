"""Check the Lean census transcription against the generated arithmetic endpoints."""
from pathlib import Path
import ast
import sys

module, tsv = map(Path, sys.argv[1:])
words = sorted({int(w) for line in tsv.read_text().splitlines()[1:] for w in line.split()[:2]})
literals = module.read_text().split('def census : List Nat :=', 1)[1].split('set_option', 1)[0]
assert ast.literal_eval(literals.strip()) == words and len(words) == 80
print('Lean endpoint literals agree with the 80 distinct arithmetic endpoints.')
