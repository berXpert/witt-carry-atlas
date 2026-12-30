"""Digit 1 minus digit 2 at the first and second stopping pairs."""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from contacts3.check import contact, parts, row
from derivative.check import predict, upstream
from recheck.branches import displacement


def law(h, v):
    """Return the relative s offset and signed coefficient."""
    assert h >= 1 and v in (1, 2)
    if h <= 2:
        return {
            (1, 1): (34, -1), (1, 2): (16, 1),
            (2, 1): (100, -1), (2, 2): (28, -1),
        }[h, v]
    B = 2*3**h
    a = upstream(h)
    if v == 2:
        m = a+B
    elif h == 3:
        m = a+2*B
    elif h%3 == 1:
        m = a+3*B
    else:
        extra = B//2+3*3**((h+1)//3) if h%3 == 2 else 0
        m = 6*B-a+2+extra
    return m, (-1)**((h-1)//3)


def check(h, v, driver):
    w = '1'*(2*h)+'2'+'1'*(2*v)
    m, sign = law(h, v)
    n = (m+2)//6
    assert n*6-2 == m and n > 0
    neg = predict(h+v, h)
    pos = neg+displacement(h, v)
    plus = row(w+'1', pos, pos+m, driver)
    minus = row(w+'2', neg, neg+m, driver)
    observed = contact(parts(plus, pos), parts(minus, neg))
    assert observed == sign*m, (h, v, observed, sign*m)
    print(h, v, pos, neg, pos+m, neg+m, m, n, sign, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--driver', type=Path, help='direct.cpp through h=9')
    args = parser.parse_args()
    driver = args.driver.resolve() if args.driver else None
    print('h v p_plus p_minus cap_plus cap_minus offset z_order sign')
    for h in range(1, 10 if driver else 5):
        for v in (1, 2):
            check(h, v, driver)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    main()
