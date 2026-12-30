"""Compare the signed law with Vela's archive and three new endpoints."""
import argparse
from pathlib import Path
from hashlib import sha256
from itertools import combinations, product

from law import HERE, contact, sign_head, signed_offset
from derivative.check import predict
from recheck.branches import displacement
from joint4.check import read, sections, contact as measured


def archive():
    rows = (HERE.parent/'scan5/results.txt').read_text().splitlines()
    start = rows.index('h v w n++ t++ n+- t+- n-+ t-+ n-- t--')+1
    i = 0
    for h in range(1, 10):
        for v, w in combinations(range(1, 12-h), 2):
            values = list(map(int, rows[start+i].split()))
            expected = [h, v, w]
            for b, c in product((1, 2), repeat=2):
                n, t = contact(h, v, b, w, c)
                assert contact(h, w, c, v, b) == (n, 3-t)
                expected.extend([n, t])
            assert values == expected, (values, expected)
            i += 1
    assert i == 165
    print('matched', 4*i, 'signed width contacts through level 11')


def bounds():
    count = 0
    for K in range(3, 51):
        top = sign_head(K-1, 1)[0]
        peak = signed_offset(K-2, 1, 1, 2, 2)[0]
        scale = 2*3**(K-2)
        assert 7*scale < peak < 11*scale < top
        for h in range(1, K-1):
            w = K-h
            for v in range(1, w):
                for b, c in product((1, 2), repeat=2):
                    n, _ = contact(h, v, b, w, c)
                    m = 6*n-2
                    assert m <= peak
                    assert (m == peak) == ((v, b, w, c) == (1, 1, 2, 2))
                    count += 1
    print('checked bounds for', count, 'formula values through level 50')


def trials(args):
    # Later endpoints are all at level 12. Share the h=3 negative row.
    tests = [(1, 10, 1, 11, 2), (3, 7, 1, 9, 2),
             (3, 8, 2, 9, 2), (10, 1, 1, 2, 2)]
    caps = {}
    print('h v b w c n trit')
    for h, v, b, w, c in tests:
        n, t = contact(h, v, b, w, c)
        print(h, v, b, w, c, n, t)
        for q, d in [(v, b), (w, c)]:
            p = predict(h+q, h)+(displacement(h, q) if d == 1 else 0)
            caps[h, q, d] = p, max(p+6*n-2, caps.get((h, q, d), (0, 0))[1])
    if not (args.driver or args.raw):
        return
    pairs = {}
    print('h v b p cap sha256')
    for (h, v, b), (p, cap) in caps.items():
        row = read(args, h+v, h, b, cap)
        observed, pairs[h, v, b] = sections(row)
        assert observed == p
        print(h, v, b, p, cap, sha256(row).hexdigest(), flush=True)
    for h, v, b, w, c in tests:
        actual = measured(pairs[h, v, b], pairs[h, w, c])
        assert actual == contact(h, v, b, w, c)
        print('confirmed', h, v, b, w, c, *actual)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--driver', type=Path)
    group.add_argument('--raw', type=Path)
    parser.add_argument('--save', type=Path)
    args = parser.parse_args()
    if args.save:
        if not args.driver:
            parser.error('use --save with --driver')
        args.save.mkdir()
    archive()
    bounds()
    trials(args)
