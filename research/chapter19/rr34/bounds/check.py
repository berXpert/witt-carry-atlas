"""RR34 pointwise carry identities. No RR33 matrices or relation counts."""
from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv) != 2:
    raise SystemExit("usage: python3 -B check.py /tmp/wca-rr28")

root = Path(__file__).resolve().parents[2]
ops = run_path(str(root / 'rr28/ops.py'))
R = ops['load'](Path(sys.argv[1]) / '45.txt', 708)
chart = ops['small_chart']


def check(W, sig, A, B, C, k):
    success = {0, 1, 2}
    for p in W:
        x, X, u, v, t, s, w = (p[l] for l in (0, 5, 8, 14, 20, 21, 26))
        D = w-sig*x
        d = sig*u-X-w
        r = D-d
        assert (d-(D if chart(p) == 'O' else 0)) % 3 == 0
        g, h = -t*D, -t*(s+x)
        i, j = t*t*D, t*t*(s+x)
        if C is None:
            assert (x*g+A*d) % 3 == 0
            continue
        if chart(p) == 'E' and t:
            assert t == x and v == k*x % 3
        assert (x*v*g+A*v*d+B*(t-A*x)*d+k*t*r) % 3 == 0
        assert (v*h-k*x*h) % 3 == (x*h+j) % 3 == 0
        assert (D*j+t*(X-w+sig*(s+x))) % 3 == 0
        L = v if A*C else v-B*x+B*A*t if A else B*C*t
        assert (v*i-d*L-k*t*r) % 3 == 0
        success = {l for l in success if (x*g+l*i+(1-l)*D*h) % 3 == 0}
    if C is not None:
        assert success == (set() if A*C else {A+C})


for control in (False, True):
    rows = sorted(p[:20]+(0,)+p[21:-1]+(0,) if control and chart(p) == 'E'
                  else p for p in R)
    O, E, M = ([p for p in rows if chart(p) == t] for t in 'OEM')
    file = root / 'rr29/review' / ('common.txt' if control else 'shifted.txt')
    small = [[(E+M)[int(i)] for i in line.split()] for line in file.read_text().splitlines()]
    seen, counts = set(), Counter()
    for sig in (1, 2):
        H = [p for p in O if p[0]*p[26] % 3 == sig]
        other = sorted(set(O)-set(H))
        # The only varying coordinates at fixed x and fixed old trits are
        # t and its negative. This forces zero t slope for a linear on H.
        assert len(H) == 162
        assert {p[20] for p in H} == {0, 1, 2}
        assert all((p[20]+p[-1]) % 3 == 0 for p in O)
        assert len({p[:20]+p[21:-1] for p in H}) == 54
        for J, K, A in product(range(3), repeat=3):
            points = [p for p in other if p[11] == J*p[0] % 3 and p[17] == K*p[0] % 3]
            six = [p for p in points if p[20] == A*p[0] % 3]
            pairs = [(B, C) for B, C in product(range(3), repeat=2) if C != A]
            for B, C in ([(None, None)] if control else pairs):
                pair = [] if control else [p for p in points if p[14] == B*p[0] % 3
                                           and p[20] == C*p[0] % 3]
                if pair:
                    parents = {p[:20]+p[21:-1] for p in six}
                    assert all(p[:20]+p[21:-1] in parents for p in pair)
                for index, em in enumerate(small):
                    W = H+six+pair+em
                    assert len(set(W)) == len(W) == (182 if control else 184)
                    seen.add(frozenset(W))
                    n = sum(p[20] == 0 for p in W)
                    assert n == ((68 if A else 74) if control else
                                 70 if not A else 64 if C else 66)
                    check(W, sig, A, B, C, (1-index) % 3)
                    counts[n] += 1
    assert len(seen) == sum(counts.values()) == (1134 if control else 972)
    for n in sorted(counts):
        print('45-control' if control else '45', n, counts[n],
              'xg ordinary' if control else 'two slopes' if n == 64 else 'quadratic chain')
