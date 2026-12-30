"""Independent checks of the invariant zero row and selectable controls."""
from math import comb
from cubic import component, ref


def times(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def zero(limit):
    powers = [[3], [0], [2]]
    for _ in range(3, 3**limit+1):
        a, b = powers[-2], [0]+powers[-3]
        size = max(len(a), len(b))
        powers.append([x+y for x, y in zip(a+[0]*(size-len(a)), b+[0]*(size-len(b)))])
    rows = []
    for n in range(1, limit+1):
        target = powers[3**n].copy()
        for j, row in enumerate(rows, 1):
            rows[j-1] = times(times(row, row), row)
            for k, x in enumerate(rows[j-1]):
                target[k] -= 3**j*x
        assert all(y%3**n == 0 for y in target)
        rows.append([y//3**n for y in target])
        f = ref['response']('0'*(n-1))
        a, b, c = component(f)
        assert not any(b+c) and not any(a[len(target):])
        assert a[:len(target)] == [v%3 for v in rows[-1]]
        print('B', n, 'degree', max(k for k, x in enumerate(a) if x),
              'terms', sum(bool(v) for v in a))


def digits(x):
    return sum(map(int, base3(x)))


def base3(x):
    return base3(x//3)+str(x%3) if x else ''


def count(m, weight):
    return sum(comb(m, i)*comb(m-i, weight-2*i) for i in range(weight//2+1)
               if 0 <= weight-2*i <= m-i)


def test(n, k):
    j = (n-1)//2
    q = n-j-1
    assert q%3 == 0
    r = n//3
    assert 0 < r < 3**k
    p = 3*r+1-digits(r)-q
    size = count(j-k, p)
    cols = comb(q-1, q//3-1)*comb(2*q//3, q//3)
    assert size and cols
    print('n k', n, k, 'prefix free digits', j-k, 'drop weight', p,
          'rows', size, 'columns', cols)
    if n <= 25:
        high = [a for a in range(3**(j-k)) if digits(a) == p]
        assert len(high) == size
        # One terminal-square suffix. Its high drops have digit sum q.
        tail = int('2'*(q//3)+'1'*(q//3)+'0'*(q//3-1), 3)
        for x in high:
            d = r+3**k*x+3**j*tail
            t = 3*d+1-digits(d)
            assert 2*3**(j+1) < t <= 3**(n-1) and t%3**(k+1) == 0
            a = tuple(map(int, base3(3**(n-1)-d)[::-1].ljust(n-1,'0')))
            first = next(i for i, v in enumerate(a, 1) if v)
            assert t == 3+2*(first-1)+sum((2-v)*(3**i-1) for i,v in enumerate(a,1))


if __name__ == '__main__':
    assert __debug__
    zero(6)
    for n, k in [(19, 3), (25, 4), (61, 8), (121, 11)]:
        test(n, k)
