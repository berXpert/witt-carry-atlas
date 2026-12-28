"""Compare the actual sets of unresolved Y forms, not just cardinalities."""
from pathlib import Path
from sys import argv
logs=Path(argv[1])
for j in range(403):
    expect='positive.txt' if j else 'silent.txt'
    assert (logs/str(j)).read_bytes()==Path(expect).read_bytes(),j
print('All 403 row states matched.')
