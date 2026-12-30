"""Independent F3 calculation on complete lexicographic A, B, f_n tables."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys


MOD = bytes(i % 3 for i in range(256))


def trits(x, width):
    return x.to_bytes(width, 'little').translate(MOD)


def packed(r):
    return int.from_bytes(r, 'little')


def sub(r, s):
    # Every byte is at most 2+2*2, so integer arithmetic has no carries.
    return trits(packed(r) + 2*packed(s), len(r))


def transpose(m):
    return list(map(bytes, zip(*m)))


def eliminate(m):
    """Return rightmost pivots, the determinant on the sorted pivot
    columns if all rows are independent, and a basis of the left kernel."""
    h, w = len(m), len(m[0])
    rows = [row + (1 << (8*i)).to_bytes(h, 'little') for i, row in enumerate(m)]
    det, cols = 1, []
    for col in reversed(range(w)):
        k = len(cols)
        pivot = next((i for i in range(k, h) if rows[i][col]), None)
        if pivot is None:
            continue
        cols.append(col)
        if pivot != k:
            rows[k], rows[pivot] = rows[pivot], rows[k]
            det = -det
        c = rows[k][col]
        det *= c
        row = packed(rows[k]) * c
        for i in range(k+1, h):
            if rows[i][col]:
                # c is its own inverse. All byte totals are at most 10.
                rows[i] = trits(packed(rows[i]) + (3-rows[i][col])*row, h+w)
    deps = [r[w:] for r in rows[len(cols):]]
    for d in deps:
        assert any(d) and all(sum(x*y for x, y in zip(d, c)) % 3 == 0 for c in zip(*m))
    # Reverse the decreasing list of pivot columns for the reported minor.
    return cols, (0 if deps else det*(-1)**(h*(h-1)//2) % 3), deps


def rank(m):
    return len(eliminate(m)[0]) if m else 0


def on_kernel(a, b):
    # Right kernel of B by row operations on its transpose.
    kernel = eliminate(transpose(b))[2]
    return rank([bytes(sum(x*y for x, y in zip(r, v)) % 3 for r in a) for v in kernel])


def profile(a, b, f, label):
    assert [sub(c, r) for c, r in zip(f, a)] == b
    v, det, deps = eliminate(a+b)
    d, e, j = map(rank, (a, b, f))
    h = rank([x+y for x, y in zip(a, b)])
    k = on_kernel(a, b)
    q = on_kernel(transpose(a), transpose(b))
    assert (k, q) == (len(v)-e, h-e)
    assert max(k, q) <= j
    print(label, 'A B J V H K Q', d, e, j, len(v), h, k, q)
    t = rank(list(map(sub, a, b)))
    print('A-B', t, 'optimal pairs', min(len(v)//2, d, e, j, t))
    if label == 'opposite':
        if deps:
            for relation in deps:
                print('left kernel', ''.join(map(str, relation)))
        else:
            print('minor det', det, 'columns', *sorted(v))


def table(path):
    raw = path.read_bytes()
    data = [tuple(map(int, r.split())) for r in raw.splitlines()]
    assert all(len(r) == 3 and set(r) <= {0, 1, 2} for r in data)
    assert all((a+b-1) % 3 == f for a, b, f in data)
    n, t = 1, 1
    while t < len(data):
        n += 1
        t *= 3
    assert t == len(data) and n >= 3
    j = (n-1)//2
    width = 3**(n-1-j)
    print('n', n, 'sha256', sha256(raw).hexdigest())
    words = list(product(range(3), repeat=j))
    panels = {x: transpose(data[i*width:(i+1)*width]) for i, x in enumerate(words)}
    for name in ['opposite', 'constant']:
        rows = []
        for x in words:
            y = tuple(-z % 3 for z in x) if name == 'opposite' else words[0]
            keep = x < y if name == 'opposite' else x != y
            if keep:
                rows.append([sub(r, s) for r, s in zip(panels[x], panels[y])])
        a, b, f = map(list, zip(*rows))
        profile(a, b, f, name)


if __name__ == '__main__':
    assert __debug__ and len(sys.argv) > 1
    for arg in sys.argv[1:]:
        table(Path(arg))
