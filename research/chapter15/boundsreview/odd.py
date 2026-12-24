"""Small-window tests of the exceptional odd-prime cases using ordinary convolution."""
from itertools import combinations
from math import comb


def mul(a, b, mod, width):
    c = [0]*width
    for i, x in enumerate(a[:width]):
        if x:
            for j, y in enumerate(b[:width-i]):
                c[i+j] += x*y
    return [x % mod for x in c]


def power(a, k, mod, width):
    y = [1]
    while k:
        if k % 2:
            y = mul(a, y, mod, width)
        a = mul(a, a, mod, width)
        k //= 2
    return y


def check(p):
    l = p-1
    B = l*l
    W = B+3
    # Compute p times each direct term modulo p^2 before subtracting the old power.
    direct = {}
    for j in range(2, p+2):
        raw = [comb(p**j, d) for d in range(1, W+1)]
        assert all(x % p**(j-1) == 0 for x in raw)
        direct[j] = [x//p**(j-1) % (p*p) for x in raw]
    H = [comb(p, d)//p % p for d in range(1, p)]
    first = [power(H+[(-a) % p], p, p*p, W) for a in range(p)]
    for a in range(p):
        old = first[a]
        G = {}
        for j in range(2, p+2):
            raw = [x-y for x, y in zip(direct[j], [0]*l+old)]
            assert all(x % p == 0 for x in raw)
            G[j] = [x//p % p for x in raw]
            old = power(G[j], p, p*p, W)
        assert G[p] == G[p+1]
        assert all(row[:l+3] == G[p][:l+3] for row in G.values())
        if a == 0:
            stable = G[p]
        assert G[p] == stable

        # Advance one step at a time. Only the low three coefficients of
        # the age-two product can reach this window.
        k = {i: power(g, l, p, W) for i, g in G.items()}
        for i in range(2, p+1):
            prev, curr = [0]*W, [1]+[0]*(W-1)
            for r in range(1, p*p+1):
                nxt = mul(curr, k[min(p, i+r-1)], p, W)
                if r >= 2:
                    k2 = power(G[min(p, i+r-2)], p*p-1, p, 3)
                    change = mul(prev, k2, p, 3)
                    nxt[B:] = [(x-y) % p for x, y in zip(nxt[B:], change)]
                prev, curr = curr, nxt
                if r % p:
                    assert curr[1]
                elif r < p*p:
                    assert curr[p]
                elif i == p:
                    assert curr[B] == 1
                else:
                    assert curr[i*l] == ((-1)**(i-1)*a + (i == l)) % p
                    if not curr[i*l]:
                        assert curr[i*l+2] == (-1)**(i-1)*pow(24, -1, p) % p
    for a, b in combinations(range(p), 2):
        diff = [x-y for x, y in zip(first[a][l:2*l+3], first[b][l:2*l+3])]
        assert all(x % p == 0 for x in diff)
        step = [x//p*pow(b-a, -1, p) % p for x in diff]
        assert step[0] == 1
        for r in (p, p*p):
            out = mul(step, power(stable, l*(r-1), p, l+3), p, l+3)
            assert out[l] == (a+b)*pow(2, -1, p) % p
            if not out[l]:
                assert out[l+2] == pow(24, -1, p)
    print('p', p, 'through offset', W-1, 'all first digits, i=2..%d, r=1..%d' % (p, p*p),
          'first-slot pairs', comb(p, 2))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    for prime in (5, 7, 11, 13):
        check(prime)
