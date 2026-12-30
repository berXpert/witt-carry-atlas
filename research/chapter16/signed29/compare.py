"""Compare scanner output with GMP tables generated at X_n = 0."""
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from suffix27.central import interpolate, rank


def check(sc, folder, n):
    table = (folder/f'table{n}').read_text().splitlines()
    assert len(table) == 3**(n-1)
    rows = subprocess.check_output([sc, str(n), '3', '0', str(len(table))]).decode().splitlines()
    assert len(rows) == len(table)//3
    assert all(len(r) == n+2 and r[:n-2] == t[:n-2] for r, t in zip(rows, table[::3]))
    for gap, block in ((1, 3), (0, 27)):
        values = ''.join(r[n-2] if gap else r[-3:] for r in rows)
        delta = [(int(v)-int(t[n-1-gap]))%3 for v, t in zip(values, table[::3**gap])]
        assert all(a == delta[k-k%block] for k, a in enumerate(delta))
    print(n, len(rows), 'triples OK')
    if n == 8:
        # The one-minus construction for h = 2, 4 at cut one.
        def projection(last):
            pairs = []
            for x in range(3):
                coeff = interpolate(map(int, last[x*729:(x+1)*729]), 6)
                pairs.append([(coeff[int(a, 3)]-coeff[int(b, 3)])%3
                              for a, b in [('022222', '202222'), ('220211', '222011')]])
            return pairs
        entries = projection(''.join(t[-1] for t in table))
        assert entries == projection(''.join(r[-3:] for r in rows))
        assert rank([[1]+row for row in entries]) == 3
        print('cut one, h = 2 and 4', entries, 'gain modulo constants 2')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit('Use Python with assertions, SCANNER and the directory of table6..table8')
    for n in range(6, 9):
        check(Path(sys.argv[1]).resolve(), Path(sys.argv[2]), n)
