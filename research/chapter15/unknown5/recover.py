"""Recover level, placement and digit from two labeled ASCII trit strings."""
import argparse
from functools import lru_cache
from pathlib import Path

from law import contact, depth
from derivative.check import predict
from projective3.decode import decode, degree, divide, read, references
from recheck.branches import displacement


def sections(driver, h, v, b, n):
    word = '1'*(2*h)+'2'+'1'*(2*v)+str(b)
    p = predict(h+v, h)+(displacement(h, v) if b == 1 else 0)
    return read(driver, word, p, n)


def decoder(driver):
    ref = references(driver)

    @lru_cache(maxsize=128)
    def template(h, v, b, n):
        left, right = sections(driver, h, v, b, n)
        return divide(left[::2], right[:-1:2])

    def recover(minus, plus, cap=None):
        """On-family. A level cap is optional and never inferred from length."""
        h = decode(minus, plus, ref)
        shift = len(minus)-len(minus.lstrip(b'0'))
        pairs = list(zip(minus[shift:], plus[shift:]))
        left = bytes(48+(-a-b)%3 for a, b in pairs)
        right = bytes(48+(a-b)%3 for a, b in pairs[:-1])
        H = divide(left, right)[::2]
        N = len(H)-1
        v = 1
        while cap is None or h+v <= cap:
            for b in (1, 2):
                need = depth(h, v, b, cap)
                n = min(need, N)
                if H[:n+1] == template(h, v, b, n):
                    if n < need:
                        raise ValueError('ambiguous prefix')
                    return h+v, h, b
            # Every later stop agrees with the positive triple start
            # before its first positive transition.
            if v%3 == 0 and contact(h, v, 1, v+1, 1)[0] > N:
                raise ValueError('no matching stop')
            v += 1
        raise ValueError('no match within cap')
    return recover


def test(driver):
    recover = decoder(driver)
    cases = [(k, h, k-h, b) for k in range(2, 9)
             for h in range(1, k) for b in (1, 2)]
    N = max(depth(h, v, b) for _, h, v, b in cases)
    print('common depth', N)
    print('k h b depth aligned_length')
    for k, h, v, b in cases:
        n = depth(h, v, b)
        assert n > (degree(h) if h >= 4 else 3)
        left, right = sections(driver, h, v, b, N)
        shift = (h+b+k)%7

        def model(beta):
            q = [(a+beta*t)%3 for a, t in zip(left, right)]
            return b'0'*shift + bytes(48+(2*x+sum(q[max(0, i-2):i]))%3
                                       for i, x in enumerate(q))

        pair = model(-1), model(1)
        assert recover(*pair) == (k, h, b)
        # Give only an upper bound, always at its uniform sharp length.
        for cap in range(k, 9):
            D = contact(cap-1, 1, 1, 1, 2)[0]
            assert depth(h, v, b, cap) <= D
            short = tuple(q[:shift+2*D+1] for q in pair)
            assert recover(*short, cap=cap) == (k, h, b)
        cut = shift+2*n+1
        assert recover(*(q[:cut] for q in pair)) == (k, h, b)
        try:
            recover(*(q[:cut-1] for q in pair))
        except ValueError as err:
            assert str(err) == 'ambiguous prefix', err
        else:
            raise AssertionError('one trit short should be ambiguous')
        print(k, h, b, n, 2*n+1, flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('driver', type=Path)
    parser.add_argument('--pair', nargs=2, type=Path, metavar=('MINUS_FILE', 'PLUS_FILE'))
    parser.add_argument('--cap', type=int, help='optional known upper bound K')
    args = parser.parse_args()
    if args.cap is not None and (not args.pair or args.cap < 2):
        parser.error('--cap requires --pair and an upper bound of at least 2')
    driver = args.driver.resolve()
    if args.pair:
        print(*decoder(driver)(*(f.read_bytes().strip() for f in args.pair), cap=args.cap))
    else:
        test(driver)
