"""Select using only capped forecasts for the descendants."""
from roots import roots, neg, sys
from collections import Counter

data = {}
for line in sys.stdin:
    w, c, p, q = line.split()
    data[w] = tuple(map(int, (c,p,q)))
assert len(data) == 2*len(roots)*84


def label(w):
    c, p, q = data[w]
    C, P, Q = data[neg(w)]
    assert c == C
    if c in (p,q) and c in (P,Q):
        return 'unknown'
    return 'match' if (p,q) == (Q,P) else 'failure'


def status(w):
    if any(label(w[:i]) != 'match' for i in (15,17)):
        return 'prior_or_open'
    return label(w)


for v in roots:
    group = sorted(w for w in data if w.startswith(v) and len(w)==19)
    assert len(group)==64
    print(v, Counter(map(status,group)),file=sys.stderr)
    for x in group:
        print(x, status(x), label(x), *data[x], *data[neg(x)][1:])
