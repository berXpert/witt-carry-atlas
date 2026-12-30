"""The last two ternary readings on a square set of suffixes."""
from collections import Counter
from itertools import combinations, product
from hashlib import sha256
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from balanced28.swaps import relations
from central.central import pivots


def rank(rows):
    return len(list(pivots(rows)))


def mul(a, b):
    cols = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) % 3 for col in cols] for row in a]


def ident(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def add(a, b, k):
    return [[(x+k*y) % 3 for x, y in zip(r, s)] for r, s in zip(a, b)]


def normalize(matrix):
    """Find C invertible with matrix C = [I | 0]."""
    n = len(matrix)
    rows = [list(col)+row for col, row in zip(zip(*matrix), ident(n+1))]
    for i in range(n):
        k = next(k for k in range(i, n+1) if rows[k][i])
        rows[i], rows[k] = rows[k], rows[i]
        rows[i] = [x*rows[i][i] % 3 for x in rows[i]]
        for k in range(n+1):
            if i != k:
                a = rows[k][i]
                rows[k] = [(x-a*y) % 3 for x, y in zip(rows[k], rows[i])]
    c = list(zip(*(row[n:] for row in rows)))
    assert rank(c) == n+1
    assert mul(matrix, c) == [r+[0] for r in ident(n)]
    return c


def read(folder, name, n):
    raw = (folder/name).read_bytes()
    digest = sha256(raw).hexdigest()
    assert (name+' sha256 '+digest) in (ROOT/'balanced28/results.txt').read_text().splitlines()
    assert set(raw) <= set(b'012\n')
    assert all(len(row) == n for row in raw.splitlines())
    return [tuple(map(int, r)) for r in raw.decode().splitlines()]


def square(folder, n, size):
    table = read(folder, 'table'+str(n), n)
    if n % 2 == 0:
        assert len(table) == 3*size*(108 if n == 12 else size)
        table = [r for i, r in enumerate(table) if i % (3*size) < size]
        if n == 12:
            table.extend(read(folder, 'extra12', n))
    assert len(table) == size*size
    return table


def supports(vector, j):
    """Flatten a relation across every split of its j variables."""
    out = []
    for k in range(1, j//2+1):
        width = 3**(j-k)
        for subset in combinations(range(j), k):
            order = subset+tuple(i for i in range(j) if i not in subset)
            rows = [[0]*width for _ in range(3**k)]
            for word, u in zip(product(range(3), repeat=j), vector):
                h = 0
                for i in order:
                    h = 3*h+word[i]
                a, b = divmod(h, width)
                rows[a][b] = u
            assert rank(rows) == 3**k
            out.append(3**k)
    return out


def loss(f, g, h, z, j):
    # Recover the square evaluation matrix with the last input zero.
    square = [list(sum(zip(*rows), ())) for rows in zip(f, g, h)]
    assert rank(square) == len(square)-1
    assert mul([z], square) == [[0]*len(square)]
    dual, = relations(list(zip(*square)))
    assert sum(dual) % 3 == 0
    print('  column relation', ''.join(map(str, dual)))
    a, b = supports(z, j), supports(dual, j)
    assert a == b
    print('  support ranks each side', *a)



def analyze(folder, n):
    size = 3**((n-1)//2)
    s = size//3
    t = s-1
    table = square(folder, n, size)

    def matrix(i, b=0):
        return [[r[i] for r in table[x+b:x+size:3]] for x in range(0, len(table), size)]

    f, g, h = (matrix(-1, b) for b in range(3))
    p = matrix(-2)
    d = [[1]+r+u for r, u in zip(add(g, f, -1), add(h, f, -1))]
    left = list(relations(d))
    assert len(left) == t and rank(left) == t
    x, y = mul(left, f), mul(left, p)
    assert rank(y) == t
    assert rank([r+v for r, v in zip(d, p)]) == size
    block = mul(x, normalize(y))
    m = [row[:-1] for row in block]
    v = [[row[-1]] for row in block]
    cols = []
    for _ in range(t):
        cols.append([a for a, in v])
        v = mul(m, v)
    u = list(relations(list(zip(*cols))))
    assert rank(u) == len(u) == t-rank(cols)
    assert rank(u+mul(u, m)) == len(u)
    print(n, 'D', size-t, 'penultimate gain', t, 'Krylov', t-len(u), 'residual', len(u))
    total = 0
    for k in range(3):
        a = add(m, ident(t), k)
        power = u
        losses = []
        for _ in range(len(u)+1):
            power = mul(power, a)
            losses.append(len(u)-rank(power))
            if len(losses) > 1 and losses[-2] == losses[-1]:
                break
        total += losses[-1]
        # Direct check without the change of basis.
        direct = [r+v for r, v in zip(d, add(f, p, k))]
        assert size-rank(direct) == t-rank(add(x, y, k)) == losses[0]
        if not losses[0]:
            continue
        assert losses[0] == 1
        z, = relations(direct)
        assert sum(z) % 3 == 0
        patches = mul([z], p)[0]
        first = next(i for i, value in enumerate(patches) if value)
        hist = Counter(patches)
        assert rank([row+[v[first]] for row, v in zip(direct, p)]) == size
        print('  lambda', k, 'nullities', *losses, 'first patch', first,
              'patch values 0/1/2', *(hist[i] for i in range(3)))
        print('  relation', ''.join(map(str, z)))
        if k == 0 and n in (7, 11):
            loss(f, g, h, z, (n-1)//2)
    assert total == len(u)


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit('Supply the balanced28 table directory with assertions enabled')
    for n in range(5, 13):
        analyze(Path(sys.argv[1]), n)
