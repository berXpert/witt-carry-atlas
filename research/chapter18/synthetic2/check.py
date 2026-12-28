"""Check the triangular inverse on a basis and read the published tails."""
from pathlib import Path


def residual(d, u):
    return [(u*x - (d[i//3] if i%3 == 0 else 0)) % 3 for i,x in enumerate(d)]


for q in range(1, 28):
    for u in (1, 2):
        for j in range(q):
            d = [int(i == j) for i in range(q)]
            r = residual(d, u)
            assert (not any(r)) == (j == 0 and u == 1)
            assert r[0] == (u-1)*d[0]
            a = [d[0] if u == 1 else r[0]]
            for i in range(1, q):
                a.append(u*(r[i] + (a[i//3] if i%3 == 0 else 0)) % 3)
            assert a == d

lines = Path('../lifts25/expected.txt').read_text().splitlines()[-72:]
assert len(set(lines[::3])) == 24
for i in range(0, 72, 3):
    signature, kind, _ = lines[i].split(maxsplit=2)
    x, _, a = lines[i+1].split()
    y, _, b = lines[i+2].split()
    assert (x == y) == (kind == 'single')
    assert len(a) == len(b) == 27
    d = [(int(s)-int(t)) % 3 for s,t in zip(a,b)]
    assert d[0] and not any(residual(d, int(signature[1])))
print('27 dimensions, both signs, 24 nonzero agreements')
