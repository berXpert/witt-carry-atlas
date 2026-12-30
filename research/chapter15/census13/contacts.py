"""Measure first differences of L/R in z=s^2 by exact cross products."""
import argparse
import hashlib
from pathlib import Path
from forecast import K
from derivative.check import upstream

HERE = Path(__file__).resolve().parent
LIMIT = 32768
DECIMAL = bytes(n % 3 for n in range(256))  # ASCII '0' = 48


def predicted(h):
    if h <= 4:
        return [(2, 2), (1, 1), (1, 2), (29, 1)][h-1]
    a, m = upstream(h), 3**h
    relative = a-4*m//3 if h%3 == 1 else 4*m-a+2
    assert (relative+2)%6 == 0
    return (relative+2)//6, 1 if h%2 == 0 else 2


def load_pair(raw, k, h, digest):
    data = (raw/f'k{k}h{h}').read_bytes().rstrip(b'\n')
    assert hashlib.sha256(data).hexdigest() == digest
    right = data[1::3]
    c = len(right)-len(right.lstrip(b'0'))
    assert c%2 == 1 and not data[2:3*c:3].strip(b'0')
    start = 3*c-1
    left = data[start:start+6*LIMIT:6].translate(DECIMAL)
    right = data[start+2:start+2+6*LIMIT:6].translate(DECIMAL)
    assert left[0] == 0 and right[0] in (1, 2)
    return left, right


def product(a, b, n):
    # At most n products of trits per slot, no carry in base 2^24.
    assert 4*n < 2**24 and n <= min(len(a), len(b))
    def pack(x):
        digits = bytearray(3*n)
        digits[::3] = x[:n]
        return int.from_bytes(digits, 'little')
    w = pack(a)*pack(b)
    return (w % (1 << (24*n))).to_bytes(3*n, 'little')


def difference(pair, other):
    a, b = pair
    c, d = other
    cap = min(map(len, (a, b, c, d)))
    n = min(cap, 64)
    while True:
        ad, bc = product(a, d, n), product(b, c, n)
        for i in range(n):
            # Reduction is the sum of bytes since 256 = 1 mod 3.
            j = 3*i
            t = (sum(ad[j:j+3])-sum(bc[j:j+3]))%3
            if t:
                return i, (t*b[0]*d[0])%3
        if n == cap:
            raise ValueError(f'no difference visible below z^{cap}')
        n = min(cap, 4*n)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--raw', required=True, type=Path)
    parser.add_argument('--level', required=True, type=int, choices=range(6, K+1))
    args = parser.parse_args()
    k = args.level
    lines = (HERE/'rows.txt' if k == K else HERE.parent/'gap/windows.txt').read_text().splitlines()[1:]
    digests = [s.split()[-1] for s in lines if k == K or int(s.split()[0]) == k]
    assert len(digests) == k-1
    pairs = [load_pair(args.raw, k, h, d) for h, d in enumerate(digests, 1)]
    # First four terms (through z^3) already label the first three
    # placements and distinguish those from the entire remaining class.
    heads = []
    for left, right in pairs:
        i = next(j for j in range(4) if left[j])
        heads.append((i, left[i]*right[0]%3))
    assert heads == [(3, 2), (2, 1), (1, 2)] + [(3, 1)]*(k-4)
    print('k h order trit predicted_order predicted_trit')
    results = []
    for h, (a, b) in enumerate(zip(pairs, pairs[1:]), 1):
        measured = difference(a, b)
        print(k, h, *measured, *predicted(h))
        results.append(measured)
    assert results == [predicted(h) for h in range(1, k-1)]
    assert all(x[0] < y[0] for x, y in zip(results[3:], results[4:]))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    main()
