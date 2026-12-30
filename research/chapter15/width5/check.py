"""First unequal-width contacts, oriented earlier minus later."""
import argparse
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from contacts3.check import contact, parts, row
from derivative.check import predict, upstream
from recheck.branches import displacement, restart_extra
from sign4.check import law as short_stop

# Entries indexed by first width and digit then by second width and digit.
EARLY = {
    1: ((-16, 52, 4, -16), (-16, 34, 4, -16), (4, -28), (4, -16)),
    2: ((28, -154, -46, -46), (28, 100, -46, -46), (-28, -28), (-46, -46)),
}


def signed_offset(h, v, b, w, c):
    """Return (relative offset in s, signed trit). Digit 1 is positive."""
    assert h >= 1 and v in (1, 2) and v < w and b in (1, 2) and c in (1, 2)
    if w > 3:
        w, c = 3, 1
    if h <= 2:
        value = EARLY[h][2*(v-1)+b-1][2*(w-v-1)+c-1]
        return abs(value), 1 if value > 0 else -1
    B, a, alpha = 2*3**h, upstream(h), (-1)**((h-1)//3)
    if v == 1 and (w, c) == (2, 2):
        if b == 2:
            return short_stop(h, 1)[0], -alpha
        if h == 3:
            return 538, -1
        extra = 3*B//2+9*3**(h//3) if h%3 == 0 else 0
        return a+7*B+extra, -alpha if h%3 == 2 else alpha
    if (v, b) == (2, 1):
        e = B//2+3*3**((h+1)//3) if h%3 == 2 else 0
        target = 214 if h == 3 else 6*B-a+2+e
        m = target-3*e-(restart_extra(h) if c == 1 else 0)
        if c == 1:
            return m, -alpha if h%3 == 1 else alpha
        return m, alpha if h%3 == 2 else -alpha
    return a+B, -alpha


def comparisons(h, driver):
    pairs = [((v, b), (w, c)) for v, w in ((1, 2), (1, 3), (2, 3))
             for b, c in product((1, 2), repeat=2)]
    depths = {key: 0 for key in product((1, 2, 3), (1, 2))}
    for left, right in pairs:
        m, _ = signed_offset(h, *left, *right)
        for key in (left, right):
            depths[key] = max(depths[key], m)
    readings = {}
    caps = []
    for (v, b), depth in depths.items():
        word = '1'*(2*h)+'2'+'1'*(2*v)+str(b)
        p = predict(h+v, h)+(displacement(h, v) if b == 1 else 0)
        cap = p+depth
        u = row(word, p, cap, driver)
        readings[v, b] = parts(u, p)
        caps.append(cap)
    observed = []
    for left, right in pairs:
        m, sign = signed_offset(h, *left, *right)
        actual = contact(readings[left], readings[right])
        assert actual == m*sign, (h, left, right, actual, m*sign)
        observed.append(actual)
    print(h, *caps, *observed, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--driver', type=Path, help='direct.cpp through h=7')
    args = parser.parse_args()
    driver = args.driver.resolve() if args.driver else None
    print('h cap_1+ cap_1- cap_2+ cap_2- cap_3+ cap_3- '
          '12++ 12+- 12-+ 12-- 13++ 13+- 13-+ 13-- 23++ 23+- 23-+ 23--')
    for h in range(1, 8 if driver else 5):
        comparisons(h, driver)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    main()
