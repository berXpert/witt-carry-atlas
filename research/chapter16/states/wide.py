"""Keep all interactions on the first pair, then reuse the linear profile."""
from seed import rows, square
from bench import census, test, panel, neg
from pathlib import Path
import sys


def wide(words, n):
    d = 2*3**(n//2)
    cap = 3*d
    targets = {w[:n] for w in words}
    tails = {v: set() for v in targets}
    for w in words:
        tails[w[:n]].add(w[n:n+2])
    for v, a, b in rows(n, cap, targets):
        alpha = a[d]
        # Normalize by removing powers t^d and t^(2d). Keep d slots.
        a = (list(a[d:])+[0]*d)[:d]
        b = (list(b[2*d:])+[0]*d)[:d]
        aa = square(a, d)
        fourth = square(aa, d)
        for suffix in tails[v]:
            p, q = map(int, suffix)
            x = [(y-p*u)%3 for y, u in zip(b, aa)]
            r = x[0]
            xx = square(x, d)
            A = [(a[i//3] if i%3 == 0 else 0) for i in range(2*d)]
            for i in range(d):
                A[d+i] = (A[d+i]+p*fourth[i]-q*xx[i])%3
            B = [(x[i//3] if i%3 == 0 else 0) for i in range(2*d)]
            start = 3*d//2
            Z = [(y-r*u)%3 for y, u in zip(B, square(A, 2*d))]
            yield v+suffix, (alpha, r, [alpha*y%3 for y in A[start:]], Z[start:])


if __name__ == '__main__':
    from refine import unresolved

    print('length seed pairs off match failure open failures_in_open')
    for k, t in [(13, census(Path(sys.argv[1]), 13)), (17, panel())]:
        for n in (7, 9, 11):
            seeds = dict(wide(t, n))
            print(k, n, len(t)//2, *test(t, n+2, seeds), flush=True)
            t = unresolved(t, seeds, n+2)
            if k == 13:
                for w, row in sorted(t.items()):
                    if n == 9 and w.startswith('1'):
                        print('remaining', w, max(row[2:]), max(t[neg(w)][2:]))
