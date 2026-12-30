"""Test the finite reduction on all entries, retaining only strict windows."""
from collections import Counter
from fractions import Fraction
import sys


def mul(a, b, n):
    # No carries between slots. Each coefficient is at most 4*n.
    size = ((4*n).bit_length()+7)//8

    def pack(v):
        return int.from_bytes(b''.join(x.to_bytes(size, 'little') for x in v), 'little')

    count = size*n
    raw = (pack(a)*pack(b) % (1 << (8*count))).to_bytes(count, 'little')
    return bytes(int.from_bytes(raw[j:j+size], 'little') % 3 for j in range(0, count, size))


def mix(a, b, shift, c, n):
    """Truncate a + c*t^shift*b to n terms."""
    out = bytearray(a[:n])
    out.extend(bytes(n-len(out)))
    for j in range(min(n-shift, len(b))):
        out[j+shift] = (out[j+shift] + c*b[j]) % 3
    return bytes(out)


def cube(a, n):
    out = bytearray(n)
    out[::3] = a[:(n+2)//3]
    return bytes(out)


def gap(a, b, d, e, n):
    """First excess of A^5+B^3 or A^14-lc(B)*B^9. Return n if censored."""
    a3, b3 = cube(a, n), cube(b, n)
    v = mul(mul(a, a, n), a3, n)
    if (d, e) == (3, 5):
        diff = mix(v, b3, 0, 1, n)
    else:
        assert (d, e) == (9, 14)
        diff = mix(mul(v, cube(a3, n), n), cube(b3, n), 0, -b[0], n)
    return next((j for j, c in enumerate(diff) if c), n)


def off_grid(v, lead):
    """Index relative to the leading monomial, capped at the exclusive length."""
    return next((j for j, c in enumerate(v) if c and (lead+j) % 3), len(v))


def candidates(k, d, e, a, b, path=''):
    """Visit both second signs after an initial choice survives."""
    g = 2*d-e
    while off_grid(a, d*k) == len(a) and off_grid(b, e*k) == len(b):
        assert k % 3 == 0
        k, a, b = k//3, a[::3], b[::3]
    f, h = len(a), len(b)
    assert f == ((g+1)*k+1)//2 and h == g*k+f
    yield path, gap(a, b, d, e, f) == f
    if k % 3:
        return
    square = mul(a, a, f)
    live = 0
    for i in (1, 2):
        m = mix(b, square, g*k, -i, h)
        if off_grid(m, e*k) < h:
            continue
        assert off_grid(a, d*k) < f
        ell = m[::3]
        sq, fourth = mul(ell, ell, f), mul(m, ell, h)
        for c in (1, 2):
            aa = mix(a, sq, k//3, -c, f)
            bb = mix(m, fourth, e*k//3, c, h)
            if off_grid(aa, d*k) > off_grid(a, d*k):
                live += 1
            yield from candidates(k, d, e, aa, bb, path+str(i)+str(c))
    assert live <= 1


def synthetic(d, e):
    # One formal input with a strict-window cancellation after exactly one pair.
    k, g = 3, 2*d-e
    f = ((g+1)*k+1)//2
    h = f+g*k
    a = mix(bytes([1]), bytes([1]), 1, 1, f)
    sign = 2 if d == 3 else 1
    b = mix(bytes([sign]), mul(a, a, f), g*k, 1, h)
    assert list(candidates(k, d, e, a, b)) == [('', False), ('11', True), ('12', False)]


def main():
    if not __debug__:
        raise SystemExit('Enable assertions')
    header = next(sys.stdin).strip()
    assert header.startswith('zero edges checked at equal depth ')
    print(header)
    counts = Counter()
    maxima = {}
    total = Counter()
    seen = set()
    witness = None
    for line in sys.stdin:
        w, x, y, sa, sb = line.split()
        x, y = int(x), int(y)
        assert w not in seen and len(w.split('0')[-1]) in (1, 2)
        seen.add(w)
        d, e = (3, 5) if 3*y == 5*x else (9, 14)
        k = x//d
        assert (x, y) == (d*k, e*k)
        a, b = bytes(map(int, sa)), bytes(map(int, sb))
        assert a[0] and b[0]
        assert len(a) == (4 if d == 3 else 12)*k
        assert len(b) == (2 if d == 3 else 7)*k
        n = (3 if d == 3 else 5)*k
        j = gap(a, b, d, e, n)
        if len(w) > 13:
            assert w == '10202111021001222022' and x == 11664 and j == 5265
            assert list(candidates(k, d, e, a[:k], b)) == [('', True)]
            witness = (w, x, j, Fraction(j, x))
            continue
        total[e] += 1
        if d == 3 and a[0] == b[0]:
            assert j == 0
            continue
        assert j < n, (w, x, j)
        f = ((2*d-e+1)*k+1)//2
        nodes = list(candidates(k, d, e, a[:f], b[:f+(2*d-e)*k]))
        assert len(nodes) in (1, 3) and [p for p, large in nodes if large] == ([''] if j >= f else [])
        counts[e, len(nodes), j >= f] += 1
        if e not in maxima or Fraction(j, x) > maxima[e][0]:
            maxima[e] = Fraction(j, x), w
    assert witness and total == {5: 12768, 14: 6456}
    print('external witness, depth, gap and ratio', *witness)
    for d, e in [(3, 5), (9, 14)]:
        synthetic(d, e)
        print(f'{e}/{d}', 'entries', total[e], 'max gap/depth', *maxima[e])
        for (r, size, long), count in sorted(counts.items()):
            if r == e:
                print('  states', size, 'long at entry', long, 'count', count)


if __name__ == '__main__':
    main()
