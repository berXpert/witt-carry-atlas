"""Exact one-hot output cut ranks over F3. Sites are ordered low digit first."""
from itertools import product
from pathlib import Path
from math import log2
import sys


def rank(rows):
    basis = {}
    for row in rows:
        while row:
            j = min(row)
            a = row[j]
            if j not in basis:
                basis[j] = {k: a*x%3 for k,x in row.items()}
                break
            for k, x in basis[j].items():
                y = (row.get(k,0)-a*x)%3
                if y:
                    row[k] = y
                else:
                    row.pop(k, None)
    return len(basis)


def cuts(labels, n):
    # Each row has one nonzero per suffix. Use (suffix, label) as column.
    result = []
    for j in range(1, n+1):
        m = 2**(n-j)
        result.append(rank({(k,x): 1 for k,x in enumerate(labels[i:i+m])}
                           for i in range(0, len(labels), m)))
    return result


def report(name, labels, n):
    r = cuts(labels,n)
    print(n, name, ' '.join(map(str,r)), '|', f'{sum(map(log2,r)):.6f}')
    return r


earlier = set()
for n in range(3,14,2):
    with (Path(sys.argv[1])/f'atlas{n}').open() as f:
        t = {w:tuple(map(int,line.split())) for w,line in
             zip(product(range(3),repeat=n),f,strict=True) if 0 not in w}
    sign, tie, fail = [], [], []
    for w,(d,e,p,q) in t.items():
        b = (w[0]-sum(w[1::2]))%3
        assert b == (1 if p>q else 2 if q>p else 0)
        assert bool(b) == (e==2*d)
        sign.append(b)
        tie.append(bool(b))
        fail.append((p,q) != t[tuple(3-x for x in w)][2:][::-1])
    assert report('sign',sign,n) == [2]+[3]*(n-1)
    assert report('tie',tie,n) == [2]+[3]*(n-3)+[2,2]
    report('failure',fail,n)
    initial = [x and not any(w[:i] in earlier for i in range(3,n,2))
               for w,x in zip(t,fail)]
    report('first',initial,n)
    earlier.update(w for w,x in zip(t,initial) if x)
