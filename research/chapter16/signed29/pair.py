"""Integral transition on the two intervening variables immediately before the final digit."""
from collections import Counter, defaultdict

def plus(*terms):
    out = defaultdict(int)
    for c, f in terms:
        for k, v in f.items():
            out[k] += c*v
    return {k: v for k, v in out.items() if v}


def mul(f, g):
    out = defaultdict(int)
    for k, u in f.items():
        for h, v in g.items():
            out[tuple(x+y for x, y in zip(k, h))] += u*v
    return out


def power(f, n):
    r = {(0, 0, 0, 0, 0): 1}
    for _ in range(n):
        r = mul(r, f)
    return r


def divide(f, d):
    assert all(v%d == 0 for v in f.values())
    return {k: v//d for k, v in f.items()}


def transition():
    p, q, r, x, y = [{tuple(int(i == j) for i in range(5)): 1} for j in range(5)]
    def step(base, change, own, n):
        return plus((1, power(plus((1, base), (1, change)), n)), (-1, power(base, n)),
                    (-1, power(own, n)))

    u = plus((1, y), (-1, divide(step(p, x, x, 3), 3)))
    v = divide(plus((-1, step(p, x, x, 9)), (-3, step(q, u, y, 3))), 9)
    w = divide(plus((-1, step(p, x, x, 27)), (-3, step(q, u, y, 9)),
                    (-9, step(r, v, {}, 3))), 27)

    masks = defaultdict(Counter)
    def trit(k):
        return 0 if k == 0 else 2-k%2
    for (a, b, c, h, k), coef in w.items():
        d = h+3*k
        assert a+3*b+9*c+d == 27
        if d == 9:
            assert a+b+c > 2
        if d <= 8:
            masks[trit(h), trit(k)][d, a, b, c] += coef
    return {e: {key: v%3 for key, v in f.items() if v%3} for e, f in masks.items()}


if __name__ == '__main__':
    masks = transition()
    assert set(masks) == {(a, b) for a in range(3) for b in range(3)}-{(0, 0)}
    for (a, b), f in sorted(masks.items()):
        assert min(k[0] for k in f) == a+3*b
        print(a, b, 'terms', len(f), 'by shift', sorted(Counter(k[0] for k in f).items()))
    for sign in (1, -1):
        a = plus((1, masks[1, 2]), (sign, masks[2, 1]))
        terms = {(i,j,k): c%3 for (d,i,j,k), c in a.items() if c%3 and d == 7}
        print('12', '+' if sign == 1 else '-', '21 at shift 7', sorted(terms.items()))
        if sign == 1:
            assert terms == {(5, 2, 1): 1, (8, 4, 0): 1, (14, 2, 0): 1, (20, 0, 0): 1}
