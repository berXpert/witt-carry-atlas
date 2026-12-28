"""Rebuild the eight sparse lists from the two D3 ghost replays."""
import contextlib
import io
import runpy

for n, file in [(5, 'check'), (7, 'seven')]:
    with contextlib.redirect_stdout(io.StringIO()):
        rows = runpy.run_path('../orbit3/' + file + '.py')
    for label in 'ehuv':
        a = rows[label]
        assert len(a) == (6 if label in 'eu' else 16) * (9 if n == 5 else 27)
        pairs = [(i, x) for i, x in enumerate(a) if x]
        print(f'def {label}{n} : Jet := {pairs}')
