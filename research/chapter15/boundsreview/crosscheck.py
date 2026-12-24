"""Rebuild the binary certificate using cycle-two integral lifts and GF(2)[z]."""
from pathlib import Path
import sys
from itertools import combinations

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'erasure'))
from coefficients import ghosts


def bits(v):
    return sum(x << i for i, x in enumerate(v))


def mul(a, b):
    answer = 0
    while a:
        bit = a & -a
        answer ^= b << (bit.bit_length()-1)
        a -= bit
    return answer & ((1 << 120)-1)


def main():
    # Rerun the older integral engine only to the overlap level.
    raw = {j: [] for j in range(7, 127)}
    stable = set()
    for j, _, f in ghosts(2, 126, 6, 247):
        raw[j].append(bits(f[j+1:j+121]))
        if j >= 120:
            stable.add(bits(f[1:121]))
    assert len(stable) == 1
    F = stable.pop()
    rows = {j: tuple(x ^ v[0] for x in v) for j, v in raw.items()}
    kernels = []
    for h in range(1, 7):
        k = 1 << (2**h-1-h)
        for _ in range(2**h-1):
            k = mul(k, F)
        kernels.append(k)
    for n in range(126, 255):
        values = [0]*64
        for h, k in enumerate(kernels, 1):
            for i, x in enumerate(rows[n-h]):
                values[i] ^= mul(k, x)
        if n == 126:
            assert tuple(values) == rows[n]
        rows[n] = tuple(values)
    assert all(rows[n] == rows[n+128] for n in range(120, 127))

    table = [tuple(map(int, line.split())) for line in (HERE/'windows.txt').read_text().splitlines()
             if line[0].isdigit()]
    assert [row[0] for row in table] == list(range(7, 254))
    for n, *extra in table:
        offsets = [0, 1, 4, 11, 26, 57]+extra
        mask = sum(1 << d for d in offsets)
        assert mask.bit_count() == len(offsets)
        assert min(((x ^ y) & mask).bit_count() for x, y in combinations(rows[n], 2)) >= 2
    # A narrower five-digit window cannot give the same uniform saving.
    first_five = rows[11][::2]
    pivots = {0, 1, 4, 11, 26}
    base = sum(1 << d for d in pivots)
    edges = [x ^ y for x, y in combinations(first_five, 2) if ((x ^ y) & base).bit_count() == 1]
    assert len(edges) == 80
    options = [1 << d for d in range(57) if d not in pivots]
    assert all(any(not (x & (a | b | c)) for x in edges) for a, b, c in combinations(options, 3))
    assert all(x & sum(1 << d for d in (17, 27, 38, 25)) for x in edges)
    print('PASS binary integral overlap at 126, lag return, 247 sets and five-digit obstruction at 11')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    main()
