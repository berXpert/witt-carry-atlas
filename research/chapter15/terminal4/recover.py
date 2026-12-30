"""Recover (h, terminal digit) from two labeled readings and the level."""
import argparse
from functools import lru_cache
from pathlib import Path
from law import contact
from derivative.check import predict
from recheck.branches import displacement
from projective3.decode import read, references, decode, divide


def decoder(driver):
    ref = references(driver)

    @lru_cache(None)
    def baseline(k, h, n):
        word = '1'*(2*h)+'2'+'1'*(2*(k-h))+'2'
        left, right = read(driver, word, predict(k, h), n)
        return divide(left[::2], right[:-1:2])[n]

    def recover(k, minus, plus):
        # ASCII trits in increasing s-order. Each input is promised on-family.
        if k < 2:
            raise ValueError('level must be at least two')
        h = decode(minus, plus, ref)
        if h >= k:
            raise ValueError('placement outside this level')
        n, sign = contact(h, k-h)
        shift = len(minus)-len(minus.lstrip(b'0'))
        if len(minus)-shift < 2*n+1:
            raise ValueError(f'need through relative s-degree {2*n}')
        pairs = list(zip(minus[shift:shift+2*n+1], plus[shift:shift+2*n+1]))
        left = bytes(48+(-a-b)%3 for a, b in pairs)
        right = bytes(48+(a-b)%3 for a, b in pairs[:-1])
        delta = (divide(left, right)[2*n]-baseline(k, h, n))%3
        if delta not in (0, sign):
            raise ValueError('unexpected terminal trit')
        return h, 1 if delta else 2
    return recover


def test(driver):
    recover = decoder(driver)
    for k in range(2, 9):
        depth, _ = contact(k-1, 1)
        hardest = []
        for h in range(1, k):
            v = k-h
            for b in (1, 2):
                word = '1'*(2*h)+'2'+'1'*(2*v)+str(b)
                p = predict(k, h)+(displacement(h, v) if b == 1 else 0)
                left, right = read(driver, word, p, depth)

                def label(beta):
                    a = [(x+beta*y)%3 for x, y in zip(left, right)]
                    return b'0'*(k%4)+bytes(48+(2*t+sum(a[max(0, i-2):i]))%3
                                            for i, t in enumerate(a))

                assert recover(k, label(-1), label(1)) == (h, b)
                if h == k-1:
                    hardest.append(divide(left[::2], right[:-1:2]))
        x, y = hardest
        assert x[:-1] == y[:-1] and (x[-1]-y[-1])%3 == contact(k-1, 1)[1]
        print(k, 2*(k-1), depth, 2*depth+1, x[-1], y[-1], flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('driver', type=Path)
    parser.add_argument('--level', type=int)
    parser.add_argument('--pair', nargs=2, type=Path, metavar=('MINUS_FILE', 'PLUS_FILE'))
    args = parser.parse_args()
    if (args.pair is None) != (args.level is None):
        parser.error('supply both --level and --pair, or neither for tests')
    driver = args.driver.resolve()
    if args.pair:
        print(*decoder(driver)(args.level, *(f.read_bytes().strip() for f in args.pair)))
    else:
        print('k inputs joint_depth aligned_length plus_trit minus_trit')
        test(driver)
