"""Act on all prefixes and multiple readings by a single series in the top input row."""
from itertools import product
from functools import lru_cache
from slots import interpolate, multiply, rev, words


def support(n, i, a):
    r = next(t for t, x in enumerate(a, 1) if x)
    loss = 1+sum(x*(3**t-1) for t, x in enumerate(a, 1))+2*(n-r)
    slot = 3**i+2*(n+1-i)-1-loss
    assert slot == 3+sum((2-x)*(3**t-1) for t, x in enumerate(a, 1))+2*(r-1)
    return slot, (-1)**(n-r)*a[r-1]%3


def index(word):
    return int(''.join(map(str, word)), 3)


def balanced(q):
    for e in product(range(3), repeat=q):
        counts = [e.count(d) for d in range(3)]
        if max(counts)-min(counts) <= 1:
            yield e


def slots(n, targets):
    j = (n-1)//2
    h = lambda i: 3**i+2*(n+1-i)
    out = {}
    for i, family in targets.items():
        for e in family:
            d = max(k for k, x in enumerate(e, j+1) if x != 2)
            for prefix in product(range(3), repeat=j):
                a = prefix+e
                s, c = support(n, i, a)
                assert 3**d < s <= 3**(d+1)
                assert s > h(j+1)
                if e[-1] != 2:
                    assert s > h(i-1)
                assert s not in out
                out[s] = i, index(a), c
    return out


def trial(targets):
    n = 6
    j = 2
    plan = slots(n, targets)
    h = lambda i: 3**i+2*(n+1-i)

    @lru_cache(None)
    def table(i):
        rows = [rev(w+'0'*(n-i)) for w in words(i-1)]
        return rows, [multiply(row, row) for row in rows]

    @lru_cache(None)
    def coeff(i, square, t):
        return interpolate((r[t] for r in table(i)[square]), i-1)

    data = {}
    want = {}
    for row, s in enumerate(sorted(plan)):
        i, k, c = plan[s]
        assert coeff(i, 1, h(i)-s)[k] == c
        target = (1+row+row//5+k//7)%3
        want[i, k] = target
        linear = sum(v*coeff(i, 1, h(i)-t)[k] for t, v in data.items())
        quadratic = sum(v*w*coeff(i, 0, h(i)-t-u)[k]
                        for t, v in data.items() for u, w in data.items() if t+u <= h(i))
        data[s] = (-(target+linear+quadratic)*c)%3

    # Evaluate the resulting single H on each word, not one H per prefix.
    H = [data.get(t, 0) for t in range(3**n)]
    H2 = multiply(H, H)
    for i in range(1, n+1):
        changes = []
        for y, square in zip(*table(i)):
            linear = sum(v*square[h(i)-t] for t, v in data.items() if t <= h(i))
            quadratic = sum(v*y[h(i)-t] for t, v in enumerate(H2[:h(i)+1]) if v)
            changes.append((-linear-quadratic)%3)
        if i <= j+1:
            assert not any(changes)
        else:
            image = interpolate(changes, i-1)
            width = 3**(i-j-1)
            assert not any(image[width-1::width])
            for (reading, k), value in want.items():
                if reading == i:
                    assert image[k] == value
    print('n=6 readings', *targets, 'slots', len(plan), min(plan), max(plan),
          'nonzero controls', sum(bool(v) for v in data.values()))


def count(n):
    j = (n-1)//2
    # Separate suffix and prefix losses to check the larger lists without
    # computing any coordinate polynomials or storing the full slot table.
    prefixes = list(product(range(3), repeat=j))
    adjustments = []
    for p in prefixes:
        weight = sum(x*(3**i-1) for i, x in enumerate(p, 1))
        r = next((i for i,x in enumerate(p, 1) if x), None)
        adjustments.append((weight, r))
    seen = set()
    for e in balanced(n-j-1):
        s, _ = support(n, n, prefixes[0]+e)
        r = next(k for k,x in enumerate(e,j+1) if x)
        d = max(k for k,x in enumerate(e,j+1) if x != 2)
        for weight, first in adjustments:
            v = s-weight-(2*(r-first) if first else 0)
            assert 3**d < v <= 3**(d+1) and v not in seen
            seen.add(v)
    assert min(seen) >= 2*3**(j+1)+1
    print('n', n, 'all balanced slots', len(seen), min(seen), max(seen))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use Python with assertions enabled')
    trial({6: list(balanced(3))})
    trial({5: [(0, 1), (1, 0)], 6: [e for e in balanced(3) if e[-1] != 2]})
    count(13)
    count(14)
