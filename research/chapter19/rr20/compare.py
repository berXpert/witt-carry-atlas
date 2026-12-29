"""Check the analytic law against individual keys as well as the histogram."""
from csv import DictReader
from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parent
law = run_path(str(root/'law/check.py'))
remaining = law['image'].copy()
with (root/'incidence.tsv').open() as table:
    for row in DictReader(table, delimiter='\t'):
        p = tuple(map(int, row['key']))
        depth = remaining.pop(p)
        assert int(row['depth']) == depth
        assert row['piece'] == ('G' if depth == 32808 else 'R')
        assert int(row['count']) == law['N'] * law['probability'](p, depth), row
assert not remaining
