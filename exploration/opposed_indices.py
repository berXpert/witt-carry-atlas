"""Positive digit constructions for the two formal survivor families.

All checks operate on the two-polynomial recurrence. They do not expand
the Witt addition at the very large degrees predicted by the recurrence.
"""
from argparse import ArgumentParser
from functools import lru_cache
from opposed import first_survivor, mu, predict


# Each block starts and ends at m=0, b=1. Products act right to left.
BASE = {'H': '111111', 'K': '111121', 'J': '1111111211'}
BRACKETS = {'H': 'KJ', 'K': 'HJ', 'J': 'HK'}
TARGET = {'H': (1,0,0,2), 'K': (0,2,1,0), 'J': (0,1,1,0)}
SHORT = {
    (4,1): '12111212121111211222',
    (4,2): '12121111222122112212',
    (5,1): '121212111112121111112222',
    (5,2): '121212121121121221121121',
}


def inverse_copies(order, cutoff):
    n = 1
    while n*order <= cutoff:
        n *= 3
    return n-1


@lru_cache(None)
def loop(name, j):
    """Return a digit string whose transfer is I + z^j name mod z^(j+1)."""
    if j < 1:
        raise ValueError('positive index required')
    if j == 1:
        return BASE[name]
    s, t = j//2, j-j//2
    left, right = BRACKETS[name]
    p, q = loop(left,s), loop(right,t)
    return q*inverse_copies(t,j) + p*inverse_copies(s,j) + q + p


def transfer(digits, j):
    """Truncated linear transfer by columns, without the two formal labels."""
    assert len(digits)%2 == 0
    def column(x,y):
        x, y = [x]+[0]*j, [y]+[0]*j
        b, m = 1, 0
        for h,nxt in zip(digits[::2],digits[1::2]):
            h, nxt = int(h), int(nxt)
            for i in range(j,0,-1):
                y[i] = (y[i]-b*y[i-1]+h*m*x[i-1])%3
            for i in range(j+1):
                x[i] = (x[i]-nxt*y[i])%3
            b, m = nxt, (m-nxt)%3
        assert (b,m)==(1,0)
        return x,y
    a,c = column(1,0)
    b,d = column(0,1)
    return list(zip(a,b,c,d))


def check(limit):
    for (j,f),c in SHORT.items():
        assert not mu(c) and first_survivor(c)[:2] == (f,j)
        print('Short',j,f,c,'predicted W, d, sign mod 3, ratio',predict('120'+c+'021')[3:])
    for j in range(1,limit+1):
        sizes = {}
        for name,matrix in TARGET.items():
            digits = loop(name,j)
            sizes[name] = len(digits)+2
            assert transfer(digits,j) == [(1,0,0,1)]+[(0,0,0,0)]*(j-1)+[matrix]
            center = '11'+digits
            assert not mu(center)
            if j <= 5:
                # Full polynomial check independent of the truncated transfer.
                expected = {'H': (2,j,1), 'K': (1,j,1), 'J': (1,j,2)}
                assert first_survivor(center) == expected[name]
        print('Index',j,'validated all three transfers, center lengths',sizes)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--limit',type=int,default=12)
    args = parser.parse_args()
    check(args.limit)
