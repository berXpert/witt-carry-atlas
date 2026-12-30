"""Joint depth at fixed level from two supersingular readings at one."""
import argparse
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
from subprocess import check_output
import sys

CHAPTER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAPTER))
from derivative.check import predict
from ratio3.check import divide, first
from recheck.branches import displacement

TRITS = bytes(i % 3 for i in range(256))


def read(args, k, h, digit, cap):
    name = f'k{k}h{h}' + (f'b{digit}' if digit else 'prefix')
    if args.raw:
        data = (args.raw/name).read_bytes()
    else:
        word = '1'*(2*h)+'2'+'1'*(2*(k-h))+(str(digit) if digit else '')
        data = check_output([args.driver, word, '1', str(cap)])
    assert len(data) == cap+2 and data.endswith(b'\n')
    row = data[:-1]
    assert not row.strip(b'012') and not row[1::2].strip(b'0')
    if args.save:
        with (args.save/name).open('xb') as f:
            f.write(data)
    return row


def sections(row):
    # Locate the first non-cube index independently of the recurrence.
    r = row[4::6]
    p = 4+6*(len(r)-len(r.lstrip(b'0')))
    assert p < len(row) and row[p] != 48 and not row[2:p:6].strip(b'0')
    return p, (row[p-2::6], row[p::6])


def pack(a):
    assert 4*len(a) < 2**24
    u = bytearray(3*len(a))
    u[::3] = a.translate(TRITS)
    return int.from_bytes(u, 'little')


def contact(left, right):
    """Leading degree and trit of the first quotient minus the second."""
    a, b = left
    c, d = right
    top = min(len(a), len(c))
    n = min(top, 4096)
    while True:
        # The numerator constants vanish, so n-1 denominator terms suffice.
        x = (pack(a[:n])*pack(d[:n-1])).to_bytes(6*n, 'little')
        y = (pack(c[:n])*pack(b[:n-1])).to_bytes(6*n, 'little')
        for j in range(n):
            t = (sum(x[3*j:3*j+3])-sum(y[3*j:3*j+3])) % 3
            if t:
                return j, t*b[0]*d[0] % 3
        if n == top:
            raise ValueError(f'no difference through z^{n-1}, order >= {n}')
        n = min(top, 4*n)


def square_check(args, k, h, pos, neg, p, n, t):
    """Independent prefix word. Check A_plus - A_minus = Y^2."""
    cap = p+6*n-2
    y = read(args, k, h, None, cap)
    r = next(i for i, t in enumerate(y[1:], 1) if t != 48)
    assert 2*r <= cap and pos[:2*r] == neg[:2*r]
    # Even exponents after removing s^r. The constant of Y was subtracted.
    u = y[r:cap+1-r:2]
    v = (pack(u)**2).to_bytes(6*len(u), 'little')
    delta = bytearray(b'0'*(cap+1))
    for i in range(len(u)):
        j = 2*r+2*i
        delta[j] = 48+sum(v[3*i:3*i+3]) % 3
        assert (pos[j]-neg[j]) % 3 == delta[j]-48

    # H_plus - H_minus = (R_delta/R_plus) * (H_delta - H_minus).
    d, pair = sections(delta)
    assert d > p and d == r+next(i for i, c in enumerate(y) if i%3 and c != 48)
    shift = (d-p)//6
    m, trit = contact(pair, sections(neg)[1])
    assert shift+m == n and trit*delta[d]*pos[p] % 3 == t
    print('prefix', k, h, cap, r, d, shift, m, trit, sha256(y).hexdigest())


def level(args, k, history):
    # Historical adjacent heads also apply for nonadjacent h >= 4.
    lines = (CHAPTER/'census13/contacts.txt').read_text().splitlines()[1:]
    heads = {int(h): (int(n), int(t)) for _, h, n, t, *_ in map(str.split, lines)}
    pairs, quotients, signs = {}, {}, {}
    print('k h v cap+ cap- p+ p- available n trit H+[n] H-[n] sha+ sha-')
    for h in range(1, k):
        v = k-h
        plus = (11 if v == 1 else 10)*3**k
        minus = (11 if v == 1 else 8)*3**k
        pos = read(args, k, h, 1, plus)
        neg = read(args, k, h, 2, minus)
        assert sha256(neg[:8*3**k+1]).hexdigest() == history[k, h]
        p, a = sections(pos)
        q, b = sections(neg)
        assert q == predict(k, h) and p-q == displacement(h, v)
        pairs[h, 1], pairs[h, 2] = a, b
        n, t = contact(a, b)
        signs[h] = n
        end = min(len(a[0]), len(b[0]))-1
        assert n <= end == min(plus-p+2, minus-q+2)//6
        # Independent division through the sign discrepancy, or further
        # if necessary for the different-placement comparisons.
        depth = max(n, 4096)
        assert depth <= end
        x = quotients[h, 1] = divide(a[0][:depth+1], a[1][:depth])
        y = quotients[h, 2] = divide(b[0][:depth+1], b[1][:depth])
        assert first(x, y) == (n, t)
        print(k, h, v, plus, minus, p, q, end, n, t, x[n], y[n],
              sha256(pos).hexdigest(), sha256(neg).hexdigest(), flush=True)
        if v == 1:
            assert p == q
            square_check(args, k, h, pos, neg, p, n, t)

    mixed = []
    for h, g in combinations(range(1, k), 2):
        for b, d in product((1, 2), repeat=2):
            observed = contact(pairs[h, b], pairs[g, d])
            assert observed == first(quotients[h, b], quotients[g, d])
            if h >= 4 or g == h+1:
                assert observed == heads[h]
            mixed.append(observed[0])
    assert max(mixed) == {10: 1046, 11: 2126}[k]
    assert len(mixed)+len(signs) == (k-1)*(2*k-3)
    assert max(mixed) < signs[k-1]
    assert all(n < signs[k-1] for h, n in signs.items() if h != k-1)
    print('level', k, 'pairs', len(mixed)+len(signs), 'placement', max(mixed),
          'joint', signs[k-1], 'unique maximizer h', k-1)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--driver', type=Path)
    source.add_argument('--raw', type=Path)
    parser.add_argument('--save', type=Path, help='new directory for raw driver output')
    args = parser.parse_args()
    if args.save:
        if args.raw:
            parser.error('use --save with --driver')
        args.save.mkdir()
    old = (CHAPTER/'gap/windows.txt').read_text().splitlines()[1:]
    history = {(int(k), int(h)): digest for k, h, *_, digest in map(str.split, old)}
    for k in (10, 11):
        level(args, k, history)
