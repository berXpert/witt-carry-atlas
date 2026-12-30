"""Compare terminal digits and widths across levels two through eleven."""
import argparse
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import sys

CHAPTER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAPTER))
from joint4.check import contact, read, sections
from ratio3.check import divide, first
from terminal4.law import contact as sign_contact, restart_extra, signed_offset


def history():
    """Map (h,v,b) to the previous inclusive cap, first exponent and digest."""
    old = {}
    for line in (CHAPTER/'ratio3/full.txt').read_text().splitlines():
        fields = line.split()
        if len(fields) != 12 or not fields[0].isdigit():
            continue
        k, h, cm, cp, pm, pp = map(int, fields[:6])
        old[h, k-h, 1] = cp, pp, fields[-1]
        old[h, k-h, 2] = cm, pm, fields[-2]
    for line in (CHAPTER/'joint4/full.txt').read_text().splitlines():
        fields = line.split()
        if not fields[0].isdigit():
            continue
        k, h, v, cp, cm, pp, pm = map(int, fields[:7])
        assert k == h+v
        old[h, v, 1] = cp, pp, fields[-2]
        old[h, v, 2] = cm, pm, fields[-1]
    assert len(old) == 110
    return old


def new_cap(h, v, b, old):
    if v in (4, 7) and b == 1 and h+v <= 10:
        return 12*3**(h+v)
    if v == 2 and b == 2 and h in (3, 6, 9):
        return 9*3**(h+v)
    if (h, v, b) == (9, 1, 1):
        return 15*3**10
    return old


def fit(measured, old):
    """Retrospective check in the triple variables of Cycle 4."""
    for j in (3, 6):
        for h in range(1, 11-(j+2)+1):
            B = 2*3**h
            r = B*3**j
            p = old[h, j, 1][1]
            delta = (3*B+restart_extra(h))*3**((j-3)//3)
            sigma = 1 if h == 1 or h%3 == 0 else -1
            _, neg_u = signed_offset(h, j+1)
            m, neg_rho = signed_offset(h, j+2)
            t = m-2*r

            def compare(v, b, c, offset, sign):
                n, trit = measured[(h, v, b), (h, v+1, c)]
                assert (6*n-2, trit) == (offset, sign % 3)

            compare(j+1, 1, 2, 5*r+3*delta+t, -sigma*neg_rho)
            if h+j+3 <= 11:
                compare(j+2, 1, 1, 5*r-3*delta+t, -sigma*neg_rho)
                compare(j+2, 1, 2, m, neg_rho)
                compare(j+2, 2, 1, m, -neg_rho)
                compare(j+2, 2, 2, p, -neg_u)


def scan(args):
    pairs, available, needed = {}, {}, {}
    print('h v b old_cap cap p old_end end sha256')
    old = history()
    for key, (prev, p, digest) in sorted(old.items()):
        h, v, b = key
        cap = new_cap(h, v, b, prev)
        row = read(args, h+v, h, b, cap)
        assert cap >= prev and sha256(row[:prev+1]).hexdigest() == digest
        observed, pair = sections(row)
        assert observed == p
        pairs[key] = pair
        available[key] = (prev-p+2)//6
        end = (cap-p+2)//6
        assert end+1 == len(pair[0])
        if cap > prev:
            print(*key, prev, cap, p, available[key], end, sha256(row).hexdigest())
        # Include the small head tests even when a sign difference is earlier.
        needed[key] = max(3, sign_contact(h, v)[0])

    print('h v w n++ t++ n+- t+- n-+ t-+ n-- t--')
    measured = {}
    short = []
    for h in range(1, 10):
        for v, w in combinations(range(1, 12-h), 2):
            result = []
            for b, c in product((1, 2), repeat=2):
                left, right = (h, v, b), (h, w, c)
                try:
                    n, t = contact(pairs[left], pairs[right])
                except ValueError as exc:
                    raise ValueError(f'{left} vs {right}: {exc}') from exc
                measured[left, right] = n, t
                result.extend((n, t))
                end = min(available[left], available[right])
                if end < n:
                    short.append((left, right, end, n))
                for key in (left, right):
                    needed[key] = max(needed[key], n)
            print(h, v, w, *result)
    assert len(measured) == 660 and len(short) == 12
    fit(measured, old)
    print('old_ties h v b g w c old_end n')
    for left, right, end, n in short:
        print('tie', *left, *right, end, n)

    # Divide only through the last needed trit for each candidate.
    ratios = {}
    for key, (a, b) in pairs.items():
        n = needed[key]
        assert n < len(a) and n <= len(b)
        ratios[key] = divide(a[:n+1], b[:n])
    levels = []
    for left, right in combinations(sorted(ratios), 2):
        h, v, b = left
        g, w, c = right
        n, t = first(ratios[left], ratios[right])
        if h == g:
            expected = sign_contact(h, v) if v == w else measured[left, right]
            assert (n, t) == expected
        levels.append((max(h+v, g+w), left, right, n))
    assert len(levels) == 5995
    print('K candidates pairs unequal_width_pairs placement width total aligned_length')
    for k in range(2, 12):
        rows = [(a, b, n) for j, a, b, n in levels if j <= k]
        placement = [n for a, b, n in rows if a[0] != b[0]]
        width = [(a, b, n) for a, b, n in rows if a[0] == b[0] and a[1] != b[1]]
        m = max((n for _, _, n in width), default=0)
        if width:
            assert [(a, b) for a, b, n in width if n == m] == [((k-2, 1, 1), (k-2, 2, 2))]
        depth = max(n for _, _, n in rows)
        assert [(a, b) for a, b, n in rows if n == depth] == [((k-1, 1, 1), (k-1, 1, 2))]
        size = k*(k-1)
        assert len(rows) == size*(size-1)//2
        print(k, size, len(rows), len(width), max(placement, default=0), m, depth, 2*depth+1)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--raw', type=Path)
    group.add_argument('--driver', type=Path)
    parser.add_argument('--save', type=Path, help='new directory for generated files')
    args = parser.parse_args()
    if args.save:
        if args.raw:
            parser.error('use --save with --driver')
        args.save.mkdir()
    scan(args)
