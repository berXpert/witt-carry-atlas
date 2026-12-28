"""Recompute cut data, reverse transitions and sparse controls."""
import sys
import subprocess
from itertools import product
sys.path.insert(0, '../blocks')
from predict import flip, words, slots, quiet, row_back

if not __debug__:
    raise RuntimeError('enable assertions')

R = '2112121222'
seeds = ('122211211', '211112122')


def rows(w):
    m = 3**(len(w)//2)
    out = subprocess.check_output([sys.argv[1]], input=f'{w} {8*m} 2\n', text=True)
    A, B = out.split()
    assert len(A) == len(B) == 8*m+1
    return list(map(int, A[2*m:])), list(map(int, B[4*m:]))


def d(row):
    return next(i for i, c in enumerate(row) if i*c % 3)


for s, seed in enumerate(seeds, 1):
    for tail in ('', '11', '1111', '1122', '1112', '1121'):
        w = seed + (tail if s == 1 else flip(tail))
        A, B = rows(w)
        x, z = s*A[0] % 3, s*B[0] % 3
        assert x == 2 and z == slots(seeds[0]+tail)[1][0]
        if tail == '11':
            assert z == 0 and d(A) == 244
            assert next(i for i, c in enumerate(B) if c) == 162
        if tail in ('1111', '1122'):
            assert d(A)-729 == 163
        print(w, x, z, d(A), d(B))

for x, beta in product((1, 2), range(3)):
    z = beta
    history = []
    for a, b in zip(map(int, R[::2]), map(int, R[1::2])):
        z = (z-a) % 3
        history.append((a, b, z, x))
    if not z:
        assert beta == 1
        continue
    U, V = {0: -x, 1: z}, {0: z, 1: x}
    for args in reversed(history):
        U, V = row_back(U, V, *args)
    print('suffix', x, beta, sorted(U.items()), sorted(V.items()))
    if beta == 2:
        assert min(U.keys() | V.keys()) == 2
        continue
    assert U == {4: 2, 5: 3-x} and V == {3: 1, 6: x}
    for a, b in product((1, 2), repeat=2):
        P, Q = row_back(U, V, a, b, 0, x)
        assert Q == {4: 1, 7: x}
        if a == 1:
            assert P == {5: 1, 6: 3-x, 7: 1}
        else:
            assert min(P) == 6

for k in range(9):
    counts = [0, 0]
    for block in words(2*k):
        A, B = slots(seeds[0]+'11'+block+R)
        counts[0] += bool(B[0])
        counts[1] += quiet(A, B)
        if block == '1122'*(k//2):
            assert quiet(A, B) == (k == 0)
    print('pairs, ties, sparse silence', k, *counts)
