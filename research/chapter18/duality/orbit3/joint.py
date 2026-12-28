"""Joint invariants. Input is the output of sample.py."""
from collections import defaultdict
from itertools import combinations
import json
import sys

if not __debug__:
    raise RuntimeError("enable assertions")


def head(row):
    return min(row.items(), default=None)


def signature(e, h, m):
    a, b = head(e), head(h)
    if not a or not b or b[0]-a[0] != 10*m:
        return (a, b), None
    i, u = a
    j, v = b
    n = min(m, 6*m-i)
    c = v*u % 3
    r = [(d, (h.get(j+d, 0)-c*e.get(i+d, 0)) % 3) for d in range(n)]
    hit = next(((j+d, z) for d, z in r if z), None)
    # First deviation of H'/E' from c*t^(10m) via formal series division.
    inv = i*u % 3
    ratio = []
    for d in range(n):
        z = (j+d)*h.get(j+d, 0)
        z -= sum((i+d-k)*e.get(i+d-k, 0)*v0 for k, v0 in enumerate(ratio))
        ratio.append(z*inv % 3)
        if d and ratio[-1]:
            assert hit == (j+d, ratio[-1]*inv*(j+d) % 3)
            break
    else:
        assert hit is None
    assert ratio[0] == c
    return (a, b), hit


def signed(p, eps):
    return {i: v*eps**(i%2) % 3 for i, v in p.items()}


def scan():
    by = defaultdict(dict)
    for line in sys.stdin:
        w, x, s, depth, e, h = json.loads(line)
        m = 3**(len(w.lstrip('0'))//2)
        by[m][w] = (x, s, depth, dict(e), dict(h))
    for m, n in ((9,120),(27,400),(81,1760)):
        data = by[m]
        assert len(data) == n
        groups = defaultdict(list)
        for w, (x, s, depth, e, h) in data.items():
            for eps in (1, -1):
                a, b = signed(e, eps), signed(h, eps)
                key, hit = signature(a, b, m)
                groups[x,s,key].append((w, eps, depth, hit))
        candidates = []
        for rows in groups.values():
            for (w, eps, d, r), (v, z, t, u) in combinations(rows, 2):
                if eps == 1 and d != t:
                    candidates.append((w, v, z, r == u))
        for eps in (1, -1):
            pairs = [(w,v) for w,v,z,_ in candidates if z == eps]
            left = [(w,v) for w,v,z,k in candidates if z == eps and k]
            print(m, eps, 'heads', len(pairs), 'residual', len(left))
            for shift in (864, 882):
                if not left or m != 81:
                    continue
                def probe(w, sign):
                    _, _, _, e, h = data[w]
                    e, h = signed(e, sign), signed(h, sign)
                    i, x = head(e)
                    for k in (810, 864, 882):
                        j, y = head(h)
                        assert j == i+k and i+k+{810:81, 864:27, 882:9}[k] >= 1296
                        # x is its own inverse. Drop zero terms before the next head.
                        for l, c in e.items():
                            if l+k < 1296:
                                h[l+k] = (h.get(l+k, 0)-x*y*c) % 3
                        h = {l:v for l,v in h.items() if v}
                        if k == shift:
                            return head(h)
                left = [(w,v) for w,v in left if probe(w,1) == probe(v,eps)]
                print('after shift', shift, len(left))
            assert left == ([('1221121','1221122')] if (m,eps)==(27,-1) else [])
            if left:
                print('verify survivor with seven.py', left)


if __name__ == '__main__':
    scan()
