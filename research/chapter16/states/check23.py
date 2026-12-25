"""Compare the archived forecasts to an independent residual traversal."""
import sys
from ast import literal_eval
from pathlib import Path
from targets import neg, roots, ends

base = Path(__file__).resolve().parents[1]
early = {}
for line in (base / 'filter/early.txt').read_text().splitlines():
    if line.startswith('23 '):
        _, k, rest = line.split(maxsplit=2)
        early[k] = literal_eval(rest.replace(') (', '), ('))

# The archived census lists all failures in the 122 orientation.
prior = {line.split()[0] for line in (base / 'predict/results.txt').read_text().splitlines()
         if line.startswith('122')}
assert len(prior) == 275
data = {}
for line in Path(sys.argv[1]).read_text().splitlines():
    w, *row = line.split()
    assert w not in data
    data[w] = tuple(map(int, row))
expected = {x[:i] for v, _, _ in roots() for e in ends for x in (v+e, neg(v+e))
            for i in range(14, 24)}
assert data.keys() == expected
print('root D original mirror shortGap longGap failures first')
for v, short, long in roots():
    D = data[v][0]
    assert D == data[neg(v)][0]
    j, k = (t[2] for t in early[v[:13]])
    assert k-j == short and long == 3*short
    failures = first = 0
    for e in ends:
        w = v+e
        small = '0' in e
        for x, delta in [(w, j), (neg(w), k)]:
            d, b, p, q = data[x]
            assert d == (12 if small else 18)*D and b == 2*d
            delay = 39*D+delta if small else 45*D+3*delta
            assert (p, q) == ((delay, b) if x[18]=='1' else (b, delay))
        gap = max(data[neg(w)][2:])-max(data[w][2:])
        assert gap == (short if small else long)
        fresh = not any(w.startswith(z) for z in prior)
        for i in range(14, 23):
            a, c = data[w[:i]], data[neg(w[:i])]
            if a[1]==2*a[0] or c[1]==2*c[0]:
                fresh &= a[2:] == c[2:][::-1]
        assert fresh, w
        failures += bool(gap)
        first += bool(gap and fresh)
    print(v, D, j, k, short, long, failures, first)
