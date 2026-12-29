"""Shortest separating tests for the four D6 parents. Run with Python 3.9+."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'chapter18/contact-class/k11'))
from parent import decode, pull

if not __debug__:
    raise RuntimeError('enable assertions')

units = (1, 2)
pairs = list(product(units, repeat=2))


def halves(x, end=None):
    """Split by a projective column in u=1/T. Each X has constant 1."""
    levels = [defaultdict(list) for _ in range(8)]
    reverse = end is not None
    s0 = end if reverse else x
    a = x*s0 % 3

    def visit(X, Y, s, word):
        n = len(word)//2
        # At a join, deg X and deg Y are at most eight on either side.
        # The cross product has degree at most 16. Read 17 terms of Y/X.
        ratio = []
        for j in range(17):
            y = Y[j] if j < len(Y) else 0
            ratio.append((y - sum(X[i]*ratio[j-i]
                                  for i in range(1, min(j+1, len(X))))) % 3)
        levels[n][s, bytes(ratio)].append(word)
        if n == 7:
            return
        for p, q in pairs:
            z = (s+p if reverse else s-p) % 3
            c, e = p*x % 3, q*(s if reverse else z) % 3
            A, B = X+[0], Y+[0]
            for j, (v, w) in enumerate(zip(X, Y)):
                if reverse:  # adjugate
                    A[j+1] -= e*w
                    B[j] -= c*v
                    B[j+1] += c*(1+e)*w
                else:
                    A[j+1] += c*(1+e)*v + e*w
                    B[j] += c*v
            t = str(p)+str(q)
            visit([v%3 for v in A], [v%3 for v in B], z,
                  t+word if reverse else word+t)

    visit([1, a], [(-a)%3, 1], s0, '')
    return levels


def returns(x):
    left = halves(x)
    out = [set() for _ in range(15)]
    for b in units:
        right = halves(x, b)
        for n in range(1, 15):
            L, R = left[n//2], right[n-n//2]
            for k in L.keys() & R.keys():
                for a, d in product(L[k], R[k]):
                    out[n].add(a+d)
    for group in out:
        for t in group:
            ans = decode(x, 1, t)
            assert ans != 'nontie' and ans[0] > 0
    return out


def distinguishes(t, trace):
    stops = range(2, len(t)+1, 2) if trace else [len(t)]
    return len({tuple(decode(x, tau, t[:j]) for j in stops)
                for x, tau in pairs}) == 4


def main():
    A, B = returns(1), returns(2)
    assert list(map(len, A)) == list(map(len, B))
    assert list(map(len, A[1:9])) == [0, 0, 0, 1, 6, 8, 20, 7]
    print('silent returns per sign at 1..14 pairs', list(map(len, A[1:])))
    assert not any(A[i] & B[i] for i in range(1, 14))
    both = sorted(A[14] & B[14])
    assert len(both) == 6 and all(distinguishes(t, False) for t in both)
    print('first single terminal tests', both)
    t = '2112122222211121121122122111'
    assert t in both
    for x in units:
        a, b = pull(x, t)
        k = next(j for j, v in enumerate(b) if v)
        print('sign, k, multiplier', x, k, x*b[k] % 3)
        for tau in units:
            print('terminal', x, tau, *decode(x, tau, t)[:2])
    # A first separating trace must end at a return for at least one sign.
    for n in range(1, 11):
        candidates = {t for L, R in ((A, B), (B, A)) for t in L[n]
                      if any(t[:2*j] in R[j] for j in range(1, n+1))}
        if n < 10:
            assert not candidates
    assert len(candidates) == 4 and all(distinguishes(t, True) for t in candidates)
    print('first separating traces', sorted(candidates))
    assert '11211111112121121212' in candidates
    # S1 control. No test shorter than four pairs can see tau.
    assert len({tuple(decode(x, tau, t) for t in ('11211221', '22122112'))
                for x, tau in pairs}) == 4


if __name__ == '__main__':
    main()
