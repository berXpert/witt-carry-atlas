"""Copy four GP matrices to Lean. Lean checks dimensions and arithmetic."""
from ast import literal_eval
from pathlib import Path
import sys

lines = Path(sys.argv[1]).read_text().splitlines()
print("import Std\n\nnamespace Chapter14.Retained\n")
for name, tag in [('forced', 'forced block'), ('pivot', 'forced inverse'),
                  ('retained', 'retained matrix'), ('witness', 'retained inverse')]:
    text, = [s[len(tag)+1:] for s in lines if s.startswith(tag + ' ')]
    rows = [literal_eval('[' + row + ']') for row in text[1:-1].split('; ')]
    print(f'def {name} : List (List Nat) := [')
    print(',\n'.join('  ' + str(row) for row in rows) + ']\n')
print('end Chapter14.Retained')
