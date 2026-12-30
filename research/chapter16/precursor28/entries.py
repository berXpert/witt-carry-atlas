"""Emit the two lead-stripped coordinates at every 5/3 and 14/9 entry."""
from pathlib import Path
import sys

sys.path[:0] = ['research/chapter16/census13', 'exploration']
from check import load
from flags import word
from two_units import first, ghosts


def entries(directory):
    atlas = load(directory, 13)
    for n in range(1, 14):
        for i, (d, e, _, _) in enumerate(atlas[n]):
            if not i % 3 or i//3 % 3 and i//9 % 3:
                continue
            if 3*e == 5*d or 9*e == 14*d:
                yield word(n, i), d, e


def emit(exe, rows):
    data = ghosts(exe, [(w, 7*d//3 - 1, 2) for w, d, e in rows])
    for (w, d, e), (a, b) in zip(rows, data, strict=True):
        assert first(a)[0] == d and first(b)[0] == e
        print(w, d, e, a[d:], b[e:])


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit('Use python3 -B entries.py ATLAS_DIRECTORY GHOST with assertions')
    all_rows = list(entries(Path(sys.argv[1])))
    for j in range(0, len(all_rows), 100):
        emit(sys.argv[2], all_rows[j:j+100])
    # The prior signed-collision witness is separate from the survey.
    emit(sys.argv[2], [('10202111021001222022', 11664, 19440)])
