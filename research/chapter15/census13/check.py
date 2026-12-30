"""Compare independent level-13 coefficient windows with the frozen forecasts."""
import argparse
import hashlib
from pathlib import Path
from forecast import K, CAP, forecasts
from gap.check import law, profile

HERE = Path(__file__).resolve().parent
HEADER = 'h p1 p2 gap ratio c1 u_p1 u_p2 cplus ordinary quotient sha256'


def first(row, r):
    part = row[r::3]
    n = len(part) - len(part.lstrip(b'0'))
    if n == len(part):
        raise ValueError(f'no survivor in class {r} through {CAP}')
    return 3*n+r


def measure(h, data):
    assert len(data) == CAP+2 and data[-1:] == b'\n'
    f = data[:-1]
    assert not f.strip(b'012') and not f[1::2].strip(b'0')
    m = len(f) - len(f.lstrip(b'0'))
    assert m == 4*3**K and f[m] == 50
    a, b = first(f, 1), first(f, 2)
    x, y = f[a]-48, f[b]-48
    ratio = 1 if x == y else -1
    # Read the two supersingular pairs from the first index where either
    # trit is nonzero. Each entry vanishes separately before this bound.
    def survivor(sign):
        for i in range(min((a-1)//3, (b+1)//3), (CAP-1)//3+1):
            left = f[3*i-1]-48 if i else 0
            if (left + sign*(f[3*i+1]-48)) % 3:
                return i
        raise ValueError(('no Cartier survivor in window', h, sign))
    minus, plus = survivor(-1), survivor(1)
    # Odd terms vanish, so in the ordinary controls only the middle trit
    # at m/3 contributes. All earlier indices are below input order m.
    assert f[m-1:m+2] == b'020'
    gap, sign, quotient = profile(f, a)
    assert gap == b-a and sign == ratio
    return (h, a, b, gap, ratio, minus, x, y, plus, m//3, quotient,
            hashlib.sha256(f).hexdigest())


def check(rows):
    pred = list(forecasts())
    frozen = (HERE/'predictions.txt').read_text().splitlines()[1:]
    assert [tuple(map(int, line.split())) for line in frozen] == pred
    assert len(rows) == len(pred) == 12
    assert len({row[5] for row in rows}) == 12
    for row, expected in zip(rows, pred):
        h, a, b, gap, ratio, c, x, y, plus, ordinary, quotient, digest = row
        assert row[:6] == expected, (row, expected)
        assert 4*3**K <= a < b <= CAP and a%3 == 1 and b%3 == 2
        assert x in (1, 2) and y in (1, 2) and y == ratio*x%3 and gap == b-a
        assert c == plus == (a-1)//3 and ordinary == 4*3**(K-1)
        assert (gap, ratio, quotient) == law(h, K-h)
        assert len(bytes.fromhex(digest)) == 32


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--raw', type=Path, help='directory of saved k13h1 to k13h12')
    args = parser.parse_args()
    if not args.raw:
        title, *lines = (HERE/'rows.txt').read_text().splitlines()
        assert title == HEADER
        rows = []
        for line in lines:
            *nums, quotient, digest = line.split()
            rows.append((*map(int, nums), quotient, digest))
        check(rows)
        print('12 summaries and frozen forecasts agree')
        return
    print(HEADER)
    rows = []
    for h in range(1, K):
        data = (args.raw / f'k13h{h}').read_bytes()
        rows.append(measure(h, data))
        print(*rows[-1], flush=True)
    check(rows)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    main()
