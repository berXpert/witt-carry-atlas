"""Compare both stack certificates and the two-slot spot checks."""
from pathlib import Path
from itertools import product
from hashlib import sha256

here = Path(__file__).resolve().parent


def rank(rows):
    basis = {}
    for row in rows:
        v = list(row)
        for i, x in enumerate(v):
            if not x:
                continue
            if i not in basis:
                basis[i] = [z*x % 3 for z in v]
                break
            v[:] = [(z-x*y) % 3 for z, y in zip(v, basis[i])]
    return len(basis)


def difference(r, s):
    return [(x-y) % 3 for x, y in zip(r, s)]


def profile(a, b):
    j = [[(x+y) % 3 for x, y in zip(r, s)] for r, s in zip(a, b)]
    ra, rb, rj = map(rank, (a, b, j))
    v, h = rank(a+b), rank([r+s for r, s in zip(a, b)])
    assert max(v-rb, h-rb, v-ra, h-ra) <= rj <= min(v, h)
    return ra, rb, rj, v, h, v-rb, h-rb, v-ra, h-ra


def read(n):
    path = here / f'{n}.txt'
    triples = [tuple(map(int, line.split())) for line in path.read_text().splitlines()]
    assert len(triples) == 3**(n-1)
    assert all(all(x in range(3) for x in row) for row in triples)
    assert all((d+e-1) % 3 == f for d, e, f in triples)
    return triples


def test(n):
    triples = read(n)
    # Extract X_r times all later squares by interpolation, earlier digits zero.
    moments = []
    for r in (1, 2):
        step = 3**(n-1-r)
        moment = sum((x//step)*f for x, (_, _, f) in enumerate(triples[:3*step]))
        moments.append((-1)**(n-r) * moment % 3)
    assert moments == [0, [2, 0, 2, 2, 0, 0, 0, 1, 2][n-3]]
    print('M1 M2', *moments)
    j = (n-1)//2
    width = 3**(n-1-j)
    words = list(product(range(3), repeat=j))
    table = dict(zip(words, [triples[i:i+width] for i in range(0, len(triples), width)]))
    zero = words[0]
    opposite = [(x, tuple(-z % 3 for z in x)) for x in words]
    pairs = [(x, y) for x, y in opposite if x < y]
    s = (3**j-1)//2
    assert len(pairs) == s
    print('n', n, 'pairs', s, 'width', width, sha256((here / f'{n}.txt').read_bytes()).hexdigest())
    for label, indices in [('constant', [(x, zero) for x in words[1:]]),
                           ('opposite', pairs),
                           ('first-half', [(x, zero) for x in words[1:s+1]])]:
        a, b, f = ([[(r[k]-t[k]) % 3 for r, t in zip(table[x], table[y])]
                    for x, y in indices] for k in range(3))
        assert all(difference(r, u) == t for r, u, t in zip(f, a, b))
        print(label, *profile(a, b))


if __name__ == '__main__':
    assert __debug__
    print('projection A B J V H K Q K-reversed Q-reversed')
    for n in range(3, 12):
        test(n)
    for n in (9, 10, 11):
        triples = read(n)
        spots = [list(map(int, s.split())) for s in (here/'sample.txt').read_text().splitlines()]
        rows = [(x, tuple(v)) for k, x, *v in spots if k == n]
        assert len(set(x for x, _ in rows)) == 6
        assert all(triples[x] == v for x, v in rows)
        print('GMP samples', n, len(rows))
