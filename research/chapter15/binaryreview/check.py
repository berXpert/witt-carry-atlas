"""Independent C15.13 checks. Arguments are direct.cpp output and the proposed table."""
from pathlib import Path
import sys

PIVOTS = tuple(2**i-i-1 for i in range(1, 7))
WIDTH = 2**7-8
FREE = sorted(set(range(WIDTH))-set(PIVOTS))
LIMIT = 381


def read_rows(path):
    # Rows stay in input order. Bit zero is the coefficient at D_1.
    values = {}
    stable = set()
    with path.open() as stream:
        for j, line in enumerate(stream, 1):
            level, *bits = line.split()
            assert int(level) == j and len(bits) == 64
            assert all(len(row) == LIMIT+WIDTH+1 and set(row) <= {'0', '1'} for row in bits)
            if j < 7:
                continue
            assert len({row[:j+1] for row in bits}) == 1
            assert all(row[1:5] == '1011' for row in bits)
            if j >= 120:
                stable.update(row[1:121] for row in bits)
            values[j] = tuple(int(row[j+1:j+1+WIDTH][::-1], 2) for row in bits)
    assert j == LIMIT and len(stable) == 1
    return values, stable.pop()


def closure(values, stable):
    # Build each power as a product of Frobenius translates of F.
    taps = []
    support = {0}
    for h in range(1, 8):
        shift = 2**h-h-1
        if h == 7:
            assert shift == WIDTH
            break
        assert shift + 126-h >= WIDTH
        new = set()
        for i in support:
            for k, bit in enumerate(stable):
                d = i+(k << (h-1))
                if bit == '1' and d < WIDTH:
                    new.symmetric_difference_update([d])
        support = new
        taps.extend((h, shift+i) for i in support if shift+i < WIDTH)

    # Transpose to columns, each a 64-bit integer indexed by the input.
    E = {j: tuple(sum(((r ^ rows[0]) >> k & 1) << w for w, r in enumerate(rows))
                  for k in range(WIDTH)) for j, rows in values.items()}
    assert {h for h, _ in taps} == set(range(1, 7))
    for j in range(126, LIMIT+1):
        result = [0]*WIDTH
        for h, s in taps:
            for k in range(WIDTH-s):
                result[k+s] ^= E[j-h][k]
        assert tuple(result) == E[j], j
    assert E[119] != E[247]
    assert all(E[j] == E[j+128] for j in range(120, 254))
    assert E[126] != E[190]
    print('six lags: 120..125 = 248..253; 256 direct transitions match (126..381)')
    print('normalized windows: 119 differs from 247; 120..253 = 248..381; 126 differs from 190')


def neighbors(rows):
    # Relabel by the pivot transcript. Edge e is represented by the set
    # of free columns that change on it, in a 114-bit integer.
    by_key = {sum(((r >> d) & 1) << i for i, d in enumerate(PIVOTS)): r for r in rows}
    assert set(by_key) == set(range(64))
    return [sum(((r ^ by_key[k ^ (1 << i)]) >> d & 1) << b for b, d in enumerate(FREE))
            for k, r in by_key.items() for i in range(6) if (k >> i) & 1]


def triples(edges):
    # For each pair, intersect possible third columns over still-uncovered
    # edges. A pair covering every edge would invalidate the lower bound.
    all_bits = (1 << len(FREE))-1
    answers = set()
    for b in range(1, len(FREE)):
        missed = [edge for edge in edges if not (edge >> b & 1)]
        for a in range(b):
            valid = all_bits
            for edge in missed:
                if not (edge >> a & 1):
                    valid &= edge
                    if not valid:
                        break
            assert valid != all_bits, "unexpected two-column cover"
            valid &= ~((1 << (b+1))-1)
            while valid:
                c = valid.bit_length()-1
                answers.add((FREE[a], FREE[b], FREE[c]))
                valid ^= 1 << c
    return answers


def robust(rows, ds):
    assert len(set(ds)) == len(ds)
    all_bits = sum(1 << i for i in ds)
    return all(len({r & (all_bits ^ (1 << d)) for r in rows}) == len(rows) for d in ds)


def period(seq):
    return next(s for s in range(1, len(seq)+1) if seq == seq[s:]+seq[:s])


def simultaneous(edges, budget, available):
    """Cover constraints from all levels sharing one key."""
    if not edges:
        return ()
    if budget == 0:
        return None
    if budget == 1:
        for edge in edges:
            available &= edge
            if not available:
                return None
        return (FREE[available.bit_length()-1],)
    # Choose a difficult edge. Once a branch is exhausted, exclude its
    # first column from the remaining branches to avoid permutations.
    choices = min((edge & available for edge in edges), key=int.bit_count)
    while choices:
        bit = choices & -choices
        choices ^= bit
        available ^= bit
        more = simultaneous([e for e in edges if not e & bit], budget-1, available)
        if more is not None:
            return (FREE[bit.bit_length()-1],)+more
    return None


def schedule(values, wins):
    def key(n):
        return n if n < 52 else 52+(n-52) % 64

    table = {}
    for j in range(7, 116):
        edges = [e for n in range(7, 254) if key(n) == j for e in neighbors(values[n])]
        budget = 3 if j in wins else 4
        extra = simultaneous(edges, budget, (1 << len(FREE))-1)
        assert extra and len(extra) == budget
        table[j] = tuple(sorted(extra))
    for n in range(7, LIMIT+1):
        ds = table[key(n)]
        assert robust(values[n], PIVOTS+ds)
        if n <= 253:
            assert len(ds) == (3 if n in wins else 4)
    return table


def classify(values, path):
    # Derive all winning levels before consulting any proposed witness.
    assert len(FREE) == 114
    solutions = {j: triples(neighbors(values[j])) for j in range(7, 254)}
    wins = {j for j, sets in solutions.items() if sets}
    cycle = range(126, 254)
    assert period([j in wins for j in cycle]) == 64
    residues = sorted({n % 64 for n in cycle if n in wins})
    flips = [n for n in solutions if (n in wins) != (n % 64 in residues)]
    assert residues == [5, 8, 13, 15, 19, 24, 31, 34, 39, 40, 41, 47, 49, 53, 54, 55, 56, 62, 63]
    assert flips == [8, 14, 19, 21, 24, 32, 34, 39, 48, 49, 51]
    print('least eventual cost period 64; residues', *residues)
    print('exceptional levels', *flips)
    print('levels with three additions:', len(wins), 'of 247;', len(wins.intersection(cycle)), 'of 128 returning')

    # Establish upper bounds with an independent set before reading the archive.
    alternate = schedule(values, wins)
    rows = [tuple(map(int, x.split())) for x in path.read_text().splitlines()
            if x.strip() and x.split()[0].isdigit()]
    assert [x[0] for x in rows] == list(solutions)
    table = {n: ds for n, *ds in rows}
    for n in range(7, LIMIT+1):
        key = n if n <= 253 else 126+(n-126) % 128
        ds = tuple(table[key])
        assert all(d in FREE for d in ds)
        assert len(ds) == (3 if key in wins else 4)
        assert len(ds) != 3 or ds in solutions[key]
        assert robust(values[n], PIVOTS+ds)
    assert period([table[n] for n in cycle]) == 128
    bad = [n for n in cycle if not robust(values[n+64], PIVOTS+tuple(table[n]))]
    print('247 archived sets and 128 reuses pass; failures at shift 64:', len(bad))
    assert table[141] == [5, 60, 93]
    for w in (18, 2):
        bits = ''.join(str((values[205][w] >> d) & 1) for d in (*PIVOTS, *table[141]))
        print('at 205 with backups from 141:', format(w, '06b')[::-1], bits)
    assert [d for d in (*PIVOTS, *table[141]) if (values[205][18] ^ values[205][2]) >> d & 1] == [26]
    return table, alternate


def square(poly):
    out = [0]*(2*len(poly)-1)
    for i, x in enumerate(poly):
        if x:
            out[2*i] += x*x
            for j in range(i):
                out[i+j] += 2*x*poly[j]
    return out


def response(m, word):
    # Exact integer coefficients in ascending t order. Keep each old
    # coordinate raised to the appropriate power for the current ghost.
    old = [[1, 1]]
    for n in range(1, m+2):
        q = 1 << n
        row = [1+2*(word % q)]+[0]*(q-1)+[1]
        old = [square(f) for f in old]
        for i, f in enumerate(old):
            for k, x in enumerate(f):
                row[k] -= x << i
        assert row[-1] == 0 and row[-2] == -q and all(x % q == 0 for x in row)
        old.append([x//q for x in row[:-1]])
    return sum((x & 1) << i for i, x in enumerate(old[-1]))


def whole_words(values, table):
    for m in range(4, 9):
        n = m+1
        ds = [2**n-2**i-(n-i) for i in range(1, n)]
        if m < 6:
            ds += {4: [6, 17], 5: [27, 28, 45]}[m]
        else:
            ds += [ds[0]-s for s in table[n]]
            ds += [ds[i-1]-(1 if (n-i) % 2 == 0 else 3) for i in range(7, n)]
        assert min(ds) > 0 and len(ds) <= 2*m-2
        rows = [response(m, w) for w in range(2**m)]
        assert robust(rows, ds)
        if m >= 6:
            for w, f in enumerate(rows):
                assert sum(((f >> (ds[0]-s)) & 1) << s for s in range(WIDTH)) == values[n][w % 64]
        print('whole words', m, 'bits:', len(rows), 'words,', len(ds), 'deletions passed')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit('Enable assertions and supply direct output and windows.txt')
    values, stable = read_rows(Path(sys.argv[1]))
    closure(values, stable)
    table, alternate = classify(values, Path(sys.argv[2]))
    whole_words(values, table)
    print('alternate key and backup offsets; from level 52 use 52+(n-52)%64')
    for key, offsets in alternate.items():
        print(key, *offsets)
