"""Cycle two. Integer seeds, finite sign checks and optional full windows."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
CHAPTER = HERE.parent
sys.path.insert(0, str(CHAPTER))
from derivative.check import ghost, predict, upstream


def law(h, v):
    """Gap, signed coefficient ratio, eight trits of the residue quotient."""
    if h == 1:
        if v <= 3:
            return 4, 1, ('12020112', '12020012', '12102012')[v-1]
        return 16, -1, '00220110'
    if h == 2:
        return 10, 1, '01200202' if v <= 2 else '01200200'
    if h == 3:
        return 4, -1, '22012110'
    return 16, 1, '00102100'


def profile(a, p):
    """a[i] is either a trit or its ASCII code (48 is divisible by 3)."""
    assert len(a) >= p+47 and p%6 == 4 and a[p]%3
    if isinstance(a, bytes):
        assert not a[1:p:3].strip(b'0') and not a[2:p:3].strip(b'0')
    else:
        assert all(a[i]%3 == 0 for i in range(1, p) if i%3)
    denom = [a[p+6*i]%3 for i in range(8)]
    numer = [a[p+4+6*i]%3 for i in range(8)]
    q = []
    for j in range(8):
        tail = sum(q[i]*denom[j-i] for i in range(j))
        q.append((numer[j]-tail)*denom[0] % 3)
    g = next(i for i, c in enumerate(numer) if c)
    sign = (numer[g]*denom[0])%3
    assert q[g] == sign
    return 4+6*g, 1 if sign == 1 else -1, ''.join(map(str, q))


def seeds():
    def one(word, p, expected):
        cap = p+46
        a = ghost(word, cap)
        assert not any(a[1::2])
        result = profile(a, p)
        assert result == expected, (word, result, expected)
        print(word, cap, p, *result)

    print('word cap p gap ratio quotient')
    for h in (3, 4):
        one('1'*(2*h), upstream(h), law(h, 1))
    for h in (1, 2):
        prefix = '1'*(2*h)+'2'
        for v in (1, 2, 3):
            one(prefix+'1'*(2*v)+'2', predict(h+v, h), law(h, v))
        # X_3 is at d+8, so its word ends with seven positive digits.
        p = upstream(h)+(89 if h == 1 else 85)*2*3**h
        one(prefix+'1'*7, p, law(h, 4))


def archive():
    rows = (CHAPTER/'census12/rows.txt').read_text().splitlines()[1:]
    assert len(rows) == 44
    for line in rows:
        k, h, _, _, p, q, top, _, _, _, bottom = map(int, line.split()[:11])
        gap, sign, _ = law(h, k-h)
        assert q-p == gap and top == (bottom*sign)%3
    print('44 eligible gap and sign summaries matched')


def separation(h, f, p, g, q):
    """First difference of quotients for adjacent placements h and h+1."""
    j = (28, 37, 73, 655, 1045, 2125, 17557)[h-4]
    n = j+1
    assert 4*n < 2**32

    def pack(a, offset):
        digits = a[offset:offset+6*n:6]
        assert len(digits) == n
        return int.from_bytes(b''.join((x-48).to_bytes(4, 'little') for x in digits),
                              'little')

    # Compare cross products. The constant terms of the denominators are units.
    lhs = (pack(f, p+4)*pack(g, q)).to_bytes(8*n, 'little')
    rhs = (pack(f, p)*pack(g, q+4)).to_bytes(8*n, 'little')
    for i in range(n):
        delta = int.from_bytes(lhs[4*i:4*i+4], 'little') - int.from_bytes(
            rhs[4*i:4*i+4], 'little')
        assert (delta%3 != 0) == (i == j), (h, j, i)


def windows(args):
    known = {}
    for line in (CHAPTER/'census12/rows.txt').read_text().splitlines()[1:]:
        fields = line.split()
        known[tuple(map(int, fields[:2]))] = fields[-1]
    print('k h cap p gap ratio quotient sha256')
    for k in range(2, 13):
        cap = max(98, 8*3**k)
        for h in range(1, k):
            v = k-h
            word = '1'*(2*h)+'2'+'1'*(2*v)+'2'
            if args.raw:
                data = (args.raw / f'k{k}h{h}').read_bytes()
            else:
                data = subprocess.check_output([args.driver.resolve(), word, '1', str(cap)])
            assert data.endswith(b'\n') and len(data) == cap+2
            f = data[:-1]
            assert not f.strip(b'012') and not f[1::2].strip(b'0')
            digest = sha256(f).hexdigest()
            if k%3 != 2:
                assert digest == known[k, h]
            p = predict(k, h)  # proposal only, profile verifies it coefficientwise
            result = profile(f, p)
            assert result == law(h, v), (k, h, result)
            if h >= 5:
                separation(h-1, previous, prev_p, f, p)
            previous, prev_p = f, p
            print(k, h, cap, p, *result, digest, flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--driver', type=Path, help='direct.cpp executable')
    group.add_argument('--raw', type=Path, help='files k{k}h{h} including newline')
    args = parser.parse_args()
    if args.driver or args.raw:
        windows(args)
    else:
        seeds()
        archive()
