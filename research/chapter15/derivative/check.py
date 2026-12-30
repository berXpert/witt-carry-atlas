"""Cycle E1. Replay derivative predictions with initial integer ghosts."""
from fractions import Fraction
from math import comb
from pathlib import Path


def upstream(h):
    if h < 4:
        return (10, 28, 106)[h-1]
    a = 262
    for j in range(4, h):
        r = 3**j
        e = r + 3*3**((j+1)//3) if j%3 == 2 else 0
        a += 6*r + e
    return a


def predict(k, h):
    assert 1 <= h < k
    v, B, a = k-h, 2*3**h, upstream(h)
    if v <= 3:
        return a + B*(7,25,85)[v-1]
    E = 4*B if h == 1 else 3*B//2 + 3*3**((h+2)//3) if h%3 == 1 else 0
    u = a + 85*B + E
    for j in range(3, v):
        r = B*3**j
        if j%3 == 1 and j+1 < v:
            e = r + 3*(3*B+E)*3**((j-4)//3)
        elif j%3 == 2 and j+1 == v:
            e = 2*r//3 - e
        else:
            e = 0
        u += 6*r + e
    return u


def ghost(word, cap):
    # Coefficientwise integer ghosts in s=x-1, unsigned packed convolution.
    # After each product reduce mod 3^(top+1) and discard degrees above cap.
    top = len(word)+1
    modulus = 3**(top+1)
    width = (((cap+1)*modulus**2).bit_length()+7)//8

    def pack(a):
        return int.from_bytes(b''.join(x.to_bytes(width, 'little') for x in a), 'little')

    def unpack(x):
        data = x.to_bytes((x.bit_length()+7)//8, 'little')
        return [int.from_bytes(data[i:i+width], 'little') % modulus
                for i in range(0, width*(cap+1), width)]

    def cube(x):
        return pack(unpack(x*pack(unpack(x*x))))

    powers = [pack([modulus-1, 1])]
    scalar = 1
    t = pack([1, 1])
    for n, digit in enumerate(word+'0', 1):
        q = 3**n
        scalar += (0, 1, -1)[int(digit)]*q
        t = cube(t)
        rhs = unpack(t)
        rhs[0] += scalar
        powers = [cube(a) for a in powers]
        for j, a in enumerate(powers):
            for i, c in enumerate(unpack(a)):
                rhs[i] -= 3**j*c
        assert all(x%q == 0 for x in rhs)
        row = [(x//q)%3 for x in rhs]
        powers.append(pack(row))
    return row


def seed(word, cap):
    row = ghost(word, cap)
    d = next(i for i, c in enumerate(row) if i and c)
    p = next(i for i, c in enumerate(row) if i%3 and c)
    print(word, cap, d, row[d], p, row[p])
    return d, p


def main():
    def scalar(j, i):
        return Fraction(comb(3**(j+1), i), 3**(j+1)) - Fraction(comb(3**j, i), 3**j)

    delta = [scalar(4, i) - (scalar(2, i//3) if i%3 == 0 else 0)
             for i in range(27, 33)]
    assert all(d.denominator == 1 for d in delta)
    assert [int(d)%3 for d in delta] == [2, 0, 0, 0, 0, 0]
    print('Verified Delta_2 in degrees 27 through 32')
    assert seed('1'*5, 424) == (36, 46)
    assert ghost('1'*5, 424)[36] == 1
    for h in range(1, 5):
        assert seed('1'*(2*h), 424) == (2*3**h, upstream(h))
    assert seed('1'*9, 424) == (414, 424)
    for h in [1, 2]:
        B = 2*3**h
        prefix = '1'*(2*h)+'2'
        cap = 150*B
        for v in range(1, 4):
            assert seed(prefix + '1'*(2*v) + '2', cap) == (2*B*3**v, predict(h+v, h))
        e = 4*B if h == 1 else 0
        u = upstream(h) + 85*B + e
        assert seed(prefix + '1'*7, cap) == (54*B, u)
        assert seed(prefix + '1'*8, cap) == (138*B+e, u+54*B)
    chapter = Path(__file__).resolve().parents[1]
    cases = 0
    for line in (chapter/'cartier/rows.txt').read_text().splitlines():
        row = list(map(int, line.split()))
        k, h = row[:2]
        if h < k:
            assert predict(k, h) == row[14] == 3*row[15]+1
            cases += 1
    assert cases == 36
    print('Matched', cases, 'direct derivative orders through k=9')
    for line in (chapter/'review/centers.txt').read_text().splitlines():
        row = list(map(int, line.split()))
        k, h = row[:2]
        if h < k:
            assert predict(k, h) == 3*row[10]+1
    print('Predicted k=12. Columns h, p, c1')
    for h in range(1, 12):
        p = predict(12, h)
        assert p%3 == 1
        print(h, p, p//3)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    main()
