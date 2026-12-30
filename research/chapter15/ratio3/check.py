"""Independent F3 long division and terminal-digit comparison at one."""
import argparse
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from subprocess import check_output
import sys

CHAPTER = Path(__file__).resolve().parent.parent
# Cycle 2, H_h-H_(h+1) at k=13, starting at h=1.
ORDERS = (2, 1, 1, 29, 38, 74, 656, 1046, 2126, 17558, 28370)
TRITS = (2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2)


def divide(left, right):
    """Given left[0]=0, divide using only len(left)-1 denominator trits."""
    assert left[0] == 48 and right[0] != 48 and len(left) == len(right)+1

    def masks(a):
        # Bit i marks a coefficient +1 or -1 respectively.
        return [int(bytes(48+(c == b) for c in reversed(a)), 2) for b in (49, 50)]

    v, w = masks(left)
    x, y = masks(right)
    if y & 1:
        v, w, x, y = w, v, y, x
    assert x & 1
    q = bytearray()
    for _ in left:
        digit = (v & 1)-(w & 1)
        q.append(digit % 3)
        if digit:
            # Add -digit * right. Two equal signs yield the opposite sign.
            a, b = (y, x) if digit == 1 else (x, y)
            plus = (v & ~(a | b)) | (a & ~(v | w)) | (w & b)
            minus = (w & ~(a | b)) | (b & ~(v | w)) | (v & a)
            assert not (plus & minus or (plus | minus) & 1)
            v, w = plus, minus
        v >>= 1
        w >>= 1
    return bytes(q)


def quotient(row):
    # Reflection and first non-cube index are checked on the entire window.
    assert not row.strip(b'012') and not row[1::2].strip(b'0')
    right = row[4::6]
    p = 4+6*(len(right)-len(right.lstrip(b'0')))
    assert p < len(row) and row[p] != 48 and not row[2:p:6].strip(b'0')
    left = row[p-2:p-2+6*32768:6]
    right = row[p:p+6*(len(left)-1):6]
    assert len(left) >= 2
    return p, divide(left, right)


def first(a, b):
    for i, (u, v) in enumerate(zip(a, b)):
        if u != v:
            return i, (u-v) % 3
    raise ValueError(f'unresolved through degree {min(len(a), len(b))-1}')


def history():
    out = {}
    for line in (CHAPTER/'gap/windows.txt').read_text().splitlines()[1:]:
        k, h, cap, p, _, _, q, digest = line.split()
        out[int(k), int(h)] = int(cap), int(p), q, digest
    for line in (CHAPTER/'census13/rows.txt').read_text().splitlines()[1:]:
        h, p, *_, q, digest = line.split()
        out[13, int(h)] = 8*3**13, int(p), q, digest
    assert len(out) == 78
    return out


def trits(q):
    return ''.join(map(str, q[1:9]))


def row_for(driver, k, h, digit, cap, raw=None):
    if raw:
        data = (raw/f'k{k}h{h}').read_bytes()
    else:
        word = '1'*(2*h)+'2'+'1'*(2*(k-h))+str(digit)
        data = check_output([driver, word, '1', str(cap)])
    assert len(data) == cap+2 and data[-1:] == b'\n'
    return data[:-1]


def seeds():
    """Check selected discrepancies from integer ghosts, with only the needed terms."""
    sys.path.insert(0, str(CHAPTER))
    from derivative.check import ghost

    print('k h n p_minus p_plus H_minus[n] H_plus[n] difference')
    for k, h, n, pm, pp, sign in (
        (2, 1, 6, 52, 52, 2), (3, 1, 3, 160, 196, 1),
        (3, 2, 17, 154, 154, 2), (4, 1, 1, 520, 544, 2),
        (4, 2, 5, 478, 658, 2), (5, 4, 125, 1396, 1396, 2),
    ):
        prefix = '1'*(2*h)+'2'+'1'*(2*(k-h))
        pair = []
        for digit, p in (('2', pm), ('1', pp)):
            row = bytes(48+x for x in ghost(prefix+digit, p+6*n-2))
            measured, q = quotient(row)
            assert measured == p and len(q) == n+1
            pair.append(q)
        m, q = pair
        assert first(q, m) == (n, sign)
        print(k, h, n, pm, pp, m[n], q[n], sign)


def check(args):
    old = history()
    rows = []
    print('k h minus_cap plus_cap p_minus p_plus F_minus F_plus order trit sha_minus sha_plus')
    for k in range(2, args.level+1):
        raw = args.thirteen if k == 13 else args.raw
        for h in range(1, k):
            cap, p, f, digest = old[k, h]
            # The old cap can miss the sign contact when v=1.
            extended = k <= 9 and h == k-1
            end = max(540, 13*3**k) if extended else cap
            neg = row_for(args.driver, k, h, 2, end, None if extended else raw)
            assert sha256(neg[:cap+1]).hexdigest() == digest
            pm, m = quotient(neg)
            assert pm == p and trits(m) == f
            rows.append((k, h, 2, m))
            if k <= 9:
                limit = end if extended else max(144, 10*3**k)
                pos = row_for(args.driver, k, h, 1, limit)
                pp, q = quotient(pos)
                rows.append((k, h, 1, q))
                print(k, h, end, limit, pm, pp, trits(m), trits(q), *first(q, m),
                      sha256(neg).hexdigest(), sha256(pos).hexdigest(), flush=True)

    print('k minus plus mixed both_parameters')
    counts = [0, 0, 0]
    cross = 0
    for k in range(2, args.level+1):
        same = [r for r in rows if r[0] == k]
        depths = [0, 0, 0, 0]
        for (_, h, b, u), (_, g, d, v) in combinations(same, 2):
            n, t = first(u, v)
            depths[3] = max(depths[3], n)
            if h == g:
                continue
            assert h < g
            group = (2-b) if b == d else 2
            counts[group] += 1
            depths[group] = max(depths[group], n)
            if k >= 5 and (g == h+1 or h >= 4):
                assert (n, t) == (ORDERS[h-1], TRITS[h-1])
        if k <= 9:
            print(k, depths[0], depths[1], max(depths[:3]), depths[3])
        else:
            print(k, depths[0], '-', '-', '-')

    # Also compare all unequal placements at different levels.
    for (k, h, b, u), (l, g, d, v) in combinations(rows, 2):
        if h == g or k == l:
            continue
        if h > g:
            h, g, u, v = g, h, v, u
        n, t = first(u, v)
        if h >= 4:
            assert (n, t) == (ORDERS[h-1], TRITS[h-1])
        else:
            assert n <= 3
        cross += 1
    print('Within-level counts (--, ++, opposite digits), unequal h:', *counts)
    print('Across-level count, unequal h:', cross)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('driver', nargs='?', type=Path, help='omit to check integer seeds')
    parser.add_argument('--level', type=int, default=9, choices=(9, 13))
    parser.add_argument('--raw', type=Path, help='saved negative windows through k=12')
    parser.add_argument('--thirteen', type=Path, help='saved negative windows at k=13')
    options = parser.parse_args()
    if options.driver:
        check(options)
    elif options.level == 9 and not (options.raw or options.thirteen):
        seeds()
    else:
        parser.error('provide a driver for a window comparison')
