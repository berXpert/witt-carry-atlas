"""Independent F3 row-space audit for lexicographic rows of PU, then PV."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys


MOD = bytes(i % 3 for i in range(256))


def packed(row):
    return int.from_bytes(row, 'little')


def reduced(z, size):
    return z.to_bytes(size, 'little').translate(MOD)


def linear(coeffs, rows):
    """Every chunk contributes at most 63*2*2 per byte before reduction."""
    w = len(rows[0])
    assert len(coeffs) == len(rows)
    z = 0
    for i in range(0, len(rows), 63):
        z += sum(x * packed(r) for x, r in zip(coeffs[i:i+63], rows[i:i+63]))
        z = packed(reduced(z, w))
    return z.to_bytes(w, 'little')


class Elimination:
    """Process rows in input order, using the rightmost remaining pivot."""
    def __init__(self, rows, track=False):
        basis = {}
        self.rows, self.cols, self.relations = [], [], []
        h = len(rows) if track else 0
        det = 1
        for i, raw in enumerate(rows):
            # Put row coefficients at the low end, before all active columns.
            row = (1 << (8*i)).to_bytes(h, 'little') + raw if track else raw
            while True:
                end = len(row.rstrip(b'\x00'))
                if end <= h:
                    if track:
                        d = row[:h]
                        assert d[i] == 1 and not any(d[i+1:])
                        assert not any(linear(d, rows))
                        self.relations.append(d)
                    break
                j, c = end-h-1, row[end-1]
                if j not in basis:
                    # Each selected row has been changed by earlier ones only.
                    # Reverse any inversion to report columns in ascending order.
                    det *= c * (-1)**sum(k > j for k in basis)
                    basis[j] = packed(reduced(c * packed(row), len(row)))
                    self.rows.append(i)
                    self.cols.append(j)
                    break
                row = reduced(packed(row) + (3-c)*basis[j], len(row))
        self.rank = len(basis)
        self.det = det % 3
        self.cols.sort()
        if track:
            assert self.rank + len(self.relations) == h


def rank(rows):
    return Elimination(rows).rank


def ranges(xs):
    """Zero-based inclusive intervals, or a dash for the empty selection."""
    answer = []
    i = 0
    while i < len(xs):
        j = i
        while j+1 < len(xs) and xs[j+1] == xs[j]+1:
            j += 1
        answer.append(str(xs[i]) if i == j else f'{xs[i]}-{xs[j]}')
        i = j+1
    return ','.join(answer) or '-'


def digits(row):
    return ''.join(map(str, row))


def minor(label, rows, proof):
    # Check the minor again, reversing BOTH axis orders and using only
    # the selected rows and columns. Reversing both preserves determinant.
    square = [bytes(rows[i][j] for j in reversed(proof.cols)) for i in reversed(proof.rows)]
    other = Elimination(square)
    assert other.rank == proof.rank and other.det == proof.det
    print(label, 'rank', proof.rank, 'det', proof.det,
          'rows', ranges(proof.rows), 'cols', ranges(proof.cols))


def spaces(u, v):
    a, b, stack = (Elimination(m, track=True) for m in (u, v, u+v))
    for label, rows, proof in [('U', u, a), ('V', v, b), ('stack', u+v, stack)]:
        minor(label, rows, proof)
        for d in proof.relations:
            print(label, 'left relation', digits(d))

    # A stack relation (x,y) gives xU = -yV. Discard repeated or zero images.
    images = []
    for d in stack.relations:
        common = linear(d[:len(u)], u)
        assert common == linear(bytes(-c % 3 for c in d[len(u):]), v)
        images.append(common)
    shared = Elimination(images)
    assert shared.rank == a.rank + b.rank - stack.rank
    print('intersection', shared.rank)
    for i in shared.rows:
        d = stack.relations[i]
        print('common', digits(images[i]), 'U weights', digits(d[:len(u)]),
              'V weights', digits(bytes(-c % 3 for c in d[len(u):])))
    return a.rank, b.rank, stack.rank, shared.rank


def split(rows):
    """Linear, quadratic and constant coefficients in the final suffix trit."""
    parts = []
    for r in rows:
        c, p, m = r[0::3], r[1::3], r[2::3]
        ell = bytes((b-a) % 3 for a, b in zip(p, m))
        quad = bytes((-x-a-b) % 3 for x, a, b in zip(c, p, m))
        assert all((x+l+q) % 3 == a and (x-l+q) % 3 == b
                   for x, l, q, a, b in zip(c, ell, quad, p, m))
        parts.append((ell, quad, c))
    return list(map(list, zip(*parts)))


def obstruction(u, v, direct):
    """Compute the obstruction map using only lifts of nonconstant relations."""
    l, q, c = split(u)
    r, t, f = split(v)
    du = [x+y for x, y in zip(l, q)]
    dv = [x+y for x, y in zip(r, t)]
    for label, x, y in [('linear', l, r), ('quadratic', q, t)]:
        a, b, h = map(rank, (x, y, x+y))
        print(label, 'U V stack intersection', a, b, h, a+b-h)
    # K_U, K_V are the constant-only row spaces. The image of the joint
    # relations contains their sum and projects onto the obstruction image.
    a, b, h = (Elimination(m, track=True) for m in (du, dv, du+dv))
    ku = [linear(d, c) for d in a.relations]
    kv = [linear(d, f) for d in b.relations]
    both = [linear(d, c+f) for d in h.relations]
    i, j, s, z = map(rank, (ku, kv, ku+kv, both))
    assert rank(both + ku + kv) == z
    overlap = a.rank+b.rank-h.rank
    phi = z-s
    assert 0 <= phi <= overlap
    assert direct == (a.rank+i, b.rank+j, h.rank+z, i+j-s+overlap-phi)
    print('nonconstant U V stack intersection', a.rank, b.rank, h.rank, overlap)
    print('constant kernels U V common', i, j, i+j-s, 'obstruction rank', phi)
    print('stack excess over block height', h.rank-len(u))


def audit(n, u, v):
    j = (n-1)//2
    s, w = (3**j-1)//2, 3**(n-1-j)
    assert len(u) == len(v) == s
    assert all(len(r) == w and max(r) <= 2 for r in u+v)
    print('n', n, 'pairs', s, 'suffixes', w)
    direct = spaces(u, v)
    # The two signed components in these coordinates are -PV and PU+PV.
    plus = [reduced(packed(x)+packed(y), w) for x, y in zip(u, v)]
    a, b, stack, _ = direct
    p = rank(plus)
    assert max(stack-p, stack-b) <= a
    print('rank U+V', p, 'kernel gains', stack-p, stack-b)
    obstruction(u, v, direct)


def prior_rows(n):
    data = Path(__file__).resolve().parents[1]/'opposite32'/f'{n}.txt'
    triples = [tuple(map(int, line.split())) for line in data.read_text().splitlines()]
    assert len(triples) == 3**(n-1)
    assert all((a+b-1) % 3 == f for a, b, f in triples)
    j = (n-1)//2
    width = 3**(n-1-j)
    blocks = dict(zip(product(range(3), repeat=j),
                      (triples[i:i+width] for i in range(0, len(triples), width))))
    u, v = [], []
    for x in blocks:
        y = tuple(-z % 3 for z in x)
        if x < y:
            u.append(bytes((a+b-d-e) % 3
                           for (a,b,_), (d,e,_) in zip(blocks[x], blocks[y])))
            v.append(bytes((d-a) % 3 for (a,_,_), (d,_,_) in zip(blocks[x], blocks[y])))
    return u, v


def frozen(path):
    raw = path.read_bytes()
    text = raw.splitlines()
    assert len(text) in (242, 728)
    assert all(len(r) == 729 and set(r) <= set(b'012') for r in text)
    rows = [bytes(c-48 for c in r) for r in text]
    s = len(rows)//2
    print('sha256', sha256(raw).hexdigest())
    audit(12 if s == 121 else 13, rows[:s], rows[s:])


if __name__ == '__main__':
    assert __debug__ and len(sys.argv) > 1
    if sys.argv[1:] == ['--prior']:
        for n in range(3, 12):
            audit(n, *prior_rows(n))
    else:
        for arg in sys.argv[1:]:
            frozen(Path(arg))
