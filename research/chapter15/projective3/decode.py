"""Decode a placement from two trit strings in ascending s-degree."""
import argparse
from functools import lru_cache
from pathlib import Path
from subprocess import check_output
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from derivative.check import upstream, predict
from ratio3.check import divide
from recheck.branches import displacement


def degree(h):
    if h == 4:
        return 29
    r = 3**h
    m = upstream(h)-4*r//3 if h%3 == 1 else 4*r-upstream(h)+2
    assert (m+2)%6 == 0
    return (m+2)//6


def read(driver, word, p, n):
    cap = p+6*n+1
    row = check_output([driver, word, '1', str(cap)])
    assert len(row) == cap+2 and row[-1:] == b'\n'
    assert not row[:-1].strip(b'012') and row[p]%3
    assert not row[1:p:3].strip(b'0') and not row[2:p:3].strip(b'0')
    return row[p-2:cap+1:3], row[p:cap+1:3]


def references(driver):
    @lru_cache(None)
    def trit(j):
        # The first restart derivative at j+1 suffices by transfer.
        g, n = j+1, degree(j)
        p = upstream(g)+2*3**g
        l, r = read(driver, '1'*(2*g)+'21', p, n)
        return divide(l[::2], r[:-1:2])[n]
    return trit


def decode(minus, plus, reference):
    """Aligned or shifted ASCII trits with the same unknown unit, on-family."""
    if len(minus) != len(plus) or (minus+plus).strip(b'012'):
        raise ValueError('supply equally long trit strings')
    shift = len(minus)-len(minus.lstrip(b'0'))
    if shift != len(plus)-len(plus.lstrip(b'0')) or shift == len(minus):
        raise ValueError('no common leading position')
    pairs = list(zip(minus[shift:], plus[shift:]))
    l = bytes(48+(-a-b)%3 for a, b in pairs)
    r = bytes(48+(a-b)%3 for a, b in pairs)
    if l[0] != 48 or r[0] == 48:
        raise ValueError('expected opposite nonzero heads')
    if len(l) < 7:
        raise ValueError('need the first three z-coefficients')
    ratio = divide(l, r[:-1])
    if any(ratio[1::2]):
        raise ValueError('ratio is not even')
    H = ratio[::2]
    for i in range(1, 4):
        if H[i]:
            if (i, H[i]) == (3, 1):
                break
            small = {(1, 1): 1, (3, 2): 1, (2, 1): 2, (1, 2): 3}
            if (i, H[i]) not in small:
                raise ValueError('unexpected leading trit')
            return small[i, H[i]]
    else:
        raise ValueError('missing leading trit')
    j = 4
    while degree(j) < len(H):
        delta = (H[degree(j)]-reference(j))%3
        if delta == (-1)**j % 3:
            return j
        if delta:
            raise ValueError('unexpected difference')
        j += 1
    raise ValueError(f'need data through relative s-degree {2*degree(j)}')


def test(driver):
    reference = references(driver)
    for k in range(2, 10):
        for h in range(1, k):
            v = k-h
            for b in (1, 2):
                p = predict(k, h)+(displacement(h, v) if b == 1 else 0)
                n = degree(8)  # same relative precision for every input
                l, r = read(driver, '1'*(2*h)+'2'+'1'*(2*v)+str(b), p, n)

                def model(beta):
                    q = [(a+beta*t)%3 for a, t in zip(l, r)]
                    # Apply a shift and a unit with both odd and even terms.
                    return b'0'*((k+h+b)%7) + bytes(
                        48+(2*x+sum(q[max(0, i-2):i]))%3 for i, x in enumerate(q))

                assert decode(model(-1), model(1), reference) == h
        print(k, 2*(k-1), 'inputs, placement recovered without level')
    print('j c_j reference')
    for j in range(4, 9):
        print(j, degree(j), reference(j))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('driver', type=Path)
    parser.add_argument('--pair', nargs=2, metavar=('MINUS', 'PLUS'))
    args = parser.parse_args()
    driver = args.driver.resolve()
    if args.pair:
        print(decode(*(q.encode('ascii') for q in args.pair), references(driver)))
    else:
        test(driver)
