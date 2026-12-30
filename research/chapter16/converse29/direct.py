"""Replay the delayed orders at running maxima using complete words."""
import sys
sys.path[:0] = ['research/chapter16/census13', 'exploration']
from flags import word
from two_units import first, ghosts

if not __debug__ or len(sys.argv) != 2:
    raise SystemExit('Use python3 -B direct.py GHOST < RECORDS with assertions')
requests = []
for row in sys.stdin:
    n, i, a, b, c, r = map(int, row.split())
    requests.append((word(n, i)+str(a)+str(b)+str(c), r, 1))
assert requests
for (w, r, _), (coeffs,) in zip(requests, ghosts(sys.argv[1], requests), strict=True):
    assert first(coeffs)[0] == r, (w, r)
print('direct delayed-order checks', len(requests), 'last', w, r)
