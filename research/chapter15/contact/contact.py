"""Reproduce the complete pair census using balanced integral Witt ghosts."""
from itertools import combinations, product
from pathlib import Path
from sys import argv
from typing import NamedTuple


def cube(row, modulus):
    """Pack nonnegative residues with room for all ordered triples."""
    width = ((len(row)**2 * (modulus-1)**3).bit_length() + 7) // 8
    value = int.from_bytes(b''.join((x % modulus).to_bytes(width, 'little')
                                    for x in row), 'little')
    result = (value**3).to_bytes(width * (3*len(row)-2), 'little')
    return [int.from_bytes(result[i:i+width], 'little') % modulus
            for i in range(0, len(result), width)]


def centered(word):
    """Return X_n in z=(t-1)^2, complete from degree 0 through (3^n-1)/2."""
    n = len(word)+1
    modulus = 3**(n+1)
    # [1] + [1+s] - [-1+s] has zeroth coordinate 3.
    # Positive coordinates reduce to those of [1] + [1+s].
    rows = [[3]]
    constant = 1
    for j, digit in enumerate(word+'0', 1):
        q = 3**j
        constant += q * (0, 1, -1)[int(digit)]
        # 2 * binom(q, 2d) by successive exact divisions
        x = 2
        h = []
        for d in range(0, q, 2):
            h.append(x % modulus)
            x, remainder = divmod(x*(q-d)*(q-d-1), (d+1)*(d+2))
            assert not remainder
        h[0] += constant
        for k, row in enumerate(rows):
            rows[k] = cube(row, modulus)
            for l, y in enumerate(rows[k]):
                h[l] -= 3**k * y
        assert all(x % q == 0 for x in h)
        # This row is known modulo 3^(n+1-j), enough for all later ghosts.
        rows.append([x//q % (modulus//q) for x in h])
    assert rows[-1][-1] == 2
    return tuple(rows[-1])


def translate(row, a):
    """Translate by a via successive base-three digits of the exponents."""
    out = list(row)
    step = 1
    while step < len(row):
        for block in range(0, len(row), 3*step):
            for j in range(block, min(block+step, len(row)-step)):
                x = out[j+step]
                y = out[j+2*step] if j+2*step < len(row) else 0
                out[j] = (out[j] + a*x + a*a*y) % 3
                out[j+step] = (x + 2*a*y) % 3
        step *= 3
    return tuple(out)


def centers(word):
    z = centered(word)
    one = [0]*(2*len(z)-1)
    one[::2] = z
    return translate(one, -1), translate(one, 1), tuple(one)


def order(row):
    return next(j for j, a in enumerate(row) if a)


class Contact(NamedTuple):
    n: int
    length: int
    w: str
    v: str
    i: int
    degree: int
    lc: int
    r0: int
    rm1: int
    r1: int
    rinf: int
    residual: int


def measure(w, v, rows):
    assert len(w) == len(v) and w != v
    n = len(w)+1
    i = next(k for k, (a, b) in enumerate(zip(w, v), 1) if a != b)
    delta = [tuple((x-y) % 3 for x, y in zip(left, right))
             for left,right in zip(rows[w], rows[v])]
    if not any(delta[0]):
        raise ValueError(f'collision: {w}, {v}')
    a, b, c = map(order, delta)
    ri = order(delta[0][::-1])
    degree = len(delta[0])-1-ri
    residual = degree-a-b-c
    assert a == b and a > 0 and c % 2 == residual % 2 == 0 and residual >= 0
    return Contact(n, n-1, w, v, i, degree, delta[0][degree], a, b, c, ri, residual)


def words(length):
    return [''.join(w) for w in product('012', repeat=length)]


def census():
    equalities = []
    for n, count in enumerate((3, 36, 351, 3240), 2):
        rows = {w: centers(w) for w in words(n-1)}
        assert len(rows) == 3**(n-1)
        data = [measure(w, v, rows) for w, v in combinations(rows, 2)]
        assert len(data) == count
        equalities.extend((x.w, x.v) for x in data if x.residual == 0)
        print(f'n={n}  length={n-1}  words={len(rows)}  pairs={count}  collisions=0')
        for i in range(1, n):
            group = [x for x in data if x.i == i]
            assert len({x.degree for x in group}) == 1
            low = min(group, key=lambda x: x.residual)
            high = max(group, key=lambda x: x.residual)
            print(f'  i={i}  pairs={len(group)}  degree={low.degree}  '
                  f'min={low.residual} ({low.w},{low.v})  '
                  f'max={high.residual} ({high.w},{high.v})')
        yield from data
    assert equalities == [('0', '2'), ('1', '2'), ('01', '02'),
                          ('01', '10'), ('001', '002')]
    print('Equality pairs', equalities)

    # Independent extremum via the sibling identity A_001 - A_002 = A_00^2.
    assert centered('001') == tuple((x + {24: 1, 25: 1, 26: 1}.get(j, 0)) % 3
                                    for j, x in enumerate(centered('002')))
    w, v = '11211112', '11112112'
    rows = {word: centers(word) for word in (w, v)}
    for word, polys in rows.items():
        orders = tuple(map(order, polys))
        assert orders == (108, 108, 108)
        print(word, orders)
    case = measure(w, v, rows)
    assert case == Contact(9, 8, w, v, 3, 19644, 1, 132, 132, 126, 38, 19254)
    print(case)
    yield case


if __name__ == '__main__':
    if not __debug__ or argv[1:] not in ([], ['--emit']):
        raise SystemExit('Run python3 -B contact.py [--emit] with assertions enabled.')
    ledger = [Contact._fields, *census()]
    tsv = ''.join('\t'.join(map(str, record)) + '\n' for record in ledger).encode()
    path = Path(__file__).with_name('pairs.tsv')
    if argv[1:]:
        path.write_bytes(tsv)
    assert path.read_bytes() == tsv
    print(f'PASS: {len(ledger)-1} nonzero differences, complete ledger matched')
