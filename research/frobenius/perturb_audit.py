"""Test the single-change classification with the centered integer-ghost driver."""
import argparse
from collections import Counter
from signed_audit import read, run


def expected(k, h, digit):
    q = 3**k
    if digit == '0':
        return 6*q, 2
    if h % 2:
        return 4*q, 2
    u = h//2
    c = ((u+1)**2 * (-1 if u == k else 1-k+u)) % 3
    return (16*q//3, c) if c else (6*q, 2)


def main():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('driver')
    ap.add_argument('--limit', type=int, choices=range(1, 12), default=7)
    args = ap.parse_args()
    all_cases = Counter()
    for k in range(1, args.limit+1):
        q = 3**k
        for h in range(1, 2*k+1):
            for digit in '02':
                w = '1'*(h-1)+digit+'1'*(2*k-h)+'2'
                n, sign = expected(k, h, digit)
                rows = read(run(args.driver, w, 6*q), 6*q)
                for j in (1, 2):
                    found = next(((2*i, int(r[j:j+1])) for i, r in enumerate(rows)
                                  if r[j] != 48), None)
                    assert found == (n, sign), (w, j, found, (n, sign))
                assert not any(row[0] != 48 for row in rows[:(4*q if digit=='0' else 8*q//3)//2])
                all_cases[digit, str(3*n//q)+'/3', sign] += 1
    print('All positions at k=1..%d, %d single changes passed' %
          (args.limit, sum(all_cases.values())))
    for (digit, ratio, sign), count in sorted(all_cases.items()):
        print('digit', digit, 'order/q', ratio, 'residue', sign, 'count', count)


if __name__ == '__main__':
    main()
