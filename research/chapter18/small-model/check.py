"""Paper III small model. Supply the compiled exploration/fast_suffix.cpp."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def responses(words, cap):
    requests = ''.join(f'{w} {cap} 2\n' for w in words)
    lines = check_output([sys.argv[1]], input=requests, text=True).splitlines()
    assert len(lines) == len(words)
    for w, line in zip(words, lines):
        a, b = [list(map(int, row)) for row in line.split()]
        assert len(a) == len(b) == cap+1
        yield w, a, b


def mul(a, b, n):
    c = [0]*n
    for i, x in enumerate(a[:n]):
        for j, y in enumerate(b[:n-i]):
            c[i+j] = (c[i+j]+x*y)%3
    return c


def power(a, k, n):
    out = [1]
    for _ in range(k):
        out = mul(out, a, n)
    return out


def order(a):
    return next(i for i, x in enumerate(a) if x)


def graph(a, b):
    # Remove the predicted origins 18, 36 and 126 respectively.
    assert order(a) == 18 and order(b) == 36
    assert not any(a[19:24]) and not any(b[37:42])
    g = [(u+v)%3 for u, v in zip(a[18:25], b[18:25])]
    e = [(v-u)%3 for v, u in zip(b[36:45], mul(a[18:], a[18:], 9))]
    assert not any(e[:6])
    h = [(u+v+w)%3 for u,v,w in zip(power(g,7,7),
          mul(power(g,5,7),e,7), power(e[6:],3,7))]
    assert h[0] == (b[42]-a[24]-1)%3
    return 126+order(h)


def linear(p, q):
    return sum(a*b for a,b in zip(p,q))%3


plane = list(product(range(3), repeat=2))
words = [''.join(w) for w in product('12', repeat=5)]
fibers = defaultdict(list)
depth = {}
ties = 0
for w,a,b in responses(words,44):
    ties += bool(b[36])
    if (a[18], b[36]) == (2,1):
        p = a[24], b[42]
        fibers[p].append(w)
        depth[w] = graph(a,b)
assert ties == 24 and len(depth) == 8
print('32 words, 24 ties, 8 selected')
labels = {}
for p in plane:
    u,v = p
    assert bool(fibers[p]) == ((u+v)%3 != 1)
    hs = {depth[w] for w in fibers[p]}
    assert len(hs) <= 1
    h = next(iter(hs), None)
    labels[p] = h
    if h:
        assert h == (132 if (v-u)%3 == 1 else 126)
    print(u,v,','.join(fibers[p]) or '-',h or '-',Fraction(h-54,3402) if h else '-')
assert Counter(labels.values()) == {None:3,126:4,132:2}
for q in plane:
    assert any(linear(p,q)==linear(r,q) and labels[p]!=labels[r]
               for p,r in product(plane,repeat=2))
print('all 9 linear forms fail alone')

# Compute the actual binomial from final ghosts, independently of the graph.
final = {w+'0211022'+'00'+c+c:(w,int(c)) for w in depth for c in '12'}
for word,a,b in responses(final,3966):
    w,c = final[word]
    assert (order(a),order(b)) == (3402,3888)
    aa = power(a[3402:],8,79)
    bb = power(b[3888:],7,79)
    excess = order([(y+c*x)%3 for x,y in zip(aa,bb)])
    assert excess == depth[w]-54
print('16 transferred words verified through excess 78')
