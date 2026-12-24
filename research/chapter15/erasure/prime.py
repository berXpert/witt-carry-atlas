"""Independent comparisons for the exceptional offsets in the large-prime proof."""
from itertools import combinations

from coefficients import ghosts, power, multiply


def windows(p):
    l = p-1
    end = l*l+2
    rows = {(k, w[0]): [(-x) % p for x in f[1:]]
            for k, w, f in ghosts(p, p+1, 1, end+2, (0, 1, p-1))}
    G = rows[p+1, 0]
    B = power(G, l, p, 3)
    for a in (0, 1, p-1):
        assert rows[p, a] == G == rows[p+1, a]
        f = [(a*x) % p for x in B]
        f[2] = (f[2]+pow(24, -1, p)) % p
        for i in range(2, p):
            assert [(x-y) % p for x,y in zip(rows[i, a], G)][:i*l+3] == [0]*(i*l)+f
            f = [(-x) % p for x in multiply(B, f, p, 3)]
    print(p, "stable through", end, "and verified every drift through i*l+2")


def targets(p):
    l = p-1
    for i, r in [(1, p), (1, p*p), (2, p), (2, p*p)]:
        n = i+r
        j = p**i+l*r
        width = j+i*l+3
        rows = {w:f for k,w,f in ghosts(p, n, i, width, (0, 1, p-1)) if k == n}
        shifts = [p] if i == 2 and r == p else [i*l, i*l+2]
        for a,b in combinations(rows, 2):
            if a[:i-1] != b[:i-1]:
                continue
            assert rows[a][:j] == rows[b][:j]
            assert (rows[a][j]-rows[b][j]) % p == (-1)**r*(a[-1]-b[-1]) % p
            assert any(rows[a][j+x] != rows[b][j+x] for x in shifts)
        print(p, i, r, "reversal through", width-1, "shifts", shifts, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    for p in (5, 7, 11, 13):
        windows(p)
    for p in (5, 7):
        targets(p)
