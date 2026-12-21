"""Propagate the two all-ones coordinates. No three-step rule is used."""
from subprocess import check_output
import sys


def combine(*parts):
    result = {}
    for poly, sign, stride, offset in parts:
        for i, c in poly.items():
            degree = i * stride + offset
            result[degree] = (result.get(degree, 0) + sign*c) % 3
    return {i: c for i, c in result.items() if c}


def cut(p, cap):
    return {i: c for i, c in p.items() if i <= cap}


def square(p, cap):
    result = {}
    terms = sorted(p.items())
    for i, a in terms:
        for j, b in terms:
            if i+j > cap:
                break
            result[i+j] = (result.get(i+j, 0) + a*b) % 3
    return {i: c for i, c in result.items() if c}


def seed(driver, k, margin):
    q = 3**k
    word = '1' * (2*k+2)
    lines = check_output([driver, '--seed'], text=True,
                         input=f'{word} {5*q+margin}\n').splitlines()
    def parse(line, shift):
        values = list(map(int, line.split()))
        assert len(values) % 2 == 0
        p = dict(zip(values[::2], values[1::2]))
        assert all(i >= shift and c in (1, 2) for i, c in p.items())
        return cut({i-shift: c for i, c in p.items()}, q+margin)
    return parse(lines[0], 2*q), parse(lines[1], 4*q)


def advance(x, y, q, margin):
    # x and y have their baseline powers s^(2q) and s^(4q) removed.
    assert 3*margin <= q
    cap = 3*q + margin
    x4 = square(square(x, q+margin), q+margin)
    y2 = square(y, q+margin)
    xx = cut(combine((x, 1, 3, 0), (x4, -1, 1, 2*q),
                     (y2, 1, 1, 2*q)), cap)
    yy = cut(combine((y, 1, 3, 0), (square(xx, cap), 1, 1, 0)), cap)
    return xx, yy


def run(driver, start, stop):
    q = 3**start
    margin = q//3
    x, y = seed(driver, start, margin)
    print(f'ghost seed k={start} through {5*q+margin}, fixed margin {margin}')
    for k in range(start, stop+1):
        if k % 3 == 2:
            v = combine((y, 1, 1, 0), (square(x, q+margin), -1, 1, 0))
            if not v:
                print(f'k={k} M>{9*q+margin}')
                break
            i = min(v)
            sign = '+' if v[i] == 2 else '-'
            print(f'k={k} M={8*q+i} E={i-q} sign={sign}1')
            assert (i-q, v[i]) == (3**((k+4)//3), 2)
        if k < stop:
            x, y = advance(x, y, q, margin)
            q *= 3


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for start in (4, 7, 11):
        run(sys.argv[1], start, 3*start-7)
