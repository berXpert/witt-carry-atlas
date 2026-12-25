"""Extract both coefficient windows directly from truncated ghost rows."""
from itertools import product
from pathlib import Path
from runpy import run_path

lib = run_path(str(Path(__file__).resolve().parents[1]/'symmetry'/'check.py'))
rows, square = lib['rows'], lib['square']


def coefficients(n, targets=None):
    assert n >= 5 and n % 2
    d = 2*3**(n//2)
    width = d//6
    cap = 5*d//2+width
    if targets is None:
        targets = {''.join(v) for v in product('12', repeat=n)}
    for w, a, b in rows(n, cap, targets):
        a = list(a)+[0]*(cap-len(a))
        b = list(b)+[0]*(cap-len(b))
        alpha, beta = a[d], b[2*d]
        z = [(y-beta*x)%3 for y, x in zip(b, square(a, cap))]
        u = [a[i]*alpha%3 for i in range(3*d//2, 3*d//2+width)]
        yield w, alpha, beta, u, z[5*d//2:]
