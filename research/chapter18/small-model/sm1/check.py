"""SM1. Supply the compiled fast_suffix executable. Uses only stdlib."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
from runpy import run_path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("enable assertions")
support = run_path(str(Path(__file__).resolve().parents[2] / "support/check.py"))


def ghost(words, cap):
    requests = ''.join(f'{w} {cap} 2\n' for w in words)
    rows = check_output([sys.argv[1]], input=requests, text=True).splitlines()
    assert len(rows) == len(words)
    for w, row in zip(words, rows):
        a, b = [list(map(int, v)) for v in row.split()]
        assert len(a) == len(b) == cap + 1
        yield w, a, b


def power(a, k, n):
    p = [1] + [0]*(n-1)
    for _ in range(k):
        out = [0]*n
        for i,x in enumerate(a[:n]):
            if x:
                for j,y in enumerate(p[:n-i]):
                    out[i+j] += x*y
        p = [z%3 for z in out]
    return p


def head(a):
    return next(((i,c) for i,c in enumerate(a) if c), (len(a),0))


def graph(a, b):
    # In absolute degrees, truncated at 432. Products use F_3.
    x, s = a[54], b[108]
    g = [s*(u+v)%3 for u,v in zip(a,b)]
    e = [(s*v-u)%3 for u,v in zip(power(a,2,162),b)]
    assert head(g)[0] == 54 and head(e)[0] >= 126
    h = power(g,7,432)
    for i,u in enumerate(power(g,5,432)):
        if u:
            for j,v in enumerate(e[:432-i]):
                h[i+j] += u*v
    for j,v in enumerate(e[:144]):
        h[3*j] += v
    i,c = head([v%3 for v in h])
    return i, x*s*c%3


def parents():
    sparse = {w:(a,b) for w,a,b in support['histories'](3)}
    words = [''.join(d) for d in product('12',repeat=7)]
    raw = {}
    series = {}
    for w,a,b in ghost(words,161):
        aa, bb = (54,72,78,80), (108,126,132,134)
        assert all(i in aa or not v for i,v in enumerate(a[:81]))
        assert all(i in bb or not v for i,v in enumerate(b[:135]))
        raw[w] = tuple(a[i] for i in aa), tuple(b[i] for i in bb)
        if b[108]:
            series[w] = a,b
    assert raw == sparse and len(raw) == 128 and len(series) == 80
    groups = defaultdict(lambda: defaultdict(list))
    for w in series:
        a,b = raw[w]
        for k in range(1,4):
            p = sum(zip(a[1:k+1],b[1:k+1]),())
            groups[a[0],b[0],k][p].append(w)
    depths = {w:graph(*ab) for w,ab in series.items()}
    for w,(h,c) in depths.items():
        idx = support['first'](*sparse[w])
        assert idx is not None and h == (378,396,402,404)[idx]
    return groups, depths, raw


def line_kernels(n, labels):
    # Test every projective direction for a label-changing translate.
    # A bad direction excludes every higher kernel containing it.
    lines = 0
    for d in product(range(3),repeat=n):
        if head(d)[1] != 1:
            continue
        lines += 1
        assert any(labels.get(tuple((u+v)%3 for u,v in zip(p,d))) != h
                   for p,h in labels.items())
    assert lines == (3**n-1)//2
    return lines


def census(groups, depths):
    for (x,s,k), fibers in sorted(groups.items()):
        n = 2*k
        counts = Counter(depths[w][0] for ws in fibers.values() for w in ws)
        print(f'x={x} s={s} pairs={k} points={len(fibers)}/{3**n} words by h',sorted(counts.items()))
        if k == 1:
            missing = sorted(set(product(range(3),repeat=2))-set(fibers))
            print('  missing', missing)
            assert len(missing) != 3
        if k <= 2:
            for p, ws in sorted(fibers.items()):
                print(' ', ''.join(map(str,p)), ' '.join(f'{w}/{depths[w][0]}' for w in ws))
        conflicts = [(w,z,p) for p,ws in fibers.items() for w,z in combinations(ws,2)
                     if depths[w][0] != depths[z][0]]
        assert bool(conflicts) == (k==1 and x!=s)
        if conflicts:
            print('  first conflict', min(conflicts))
            continue
        labels = {p:depths[ws[0]][0] for p,ws in fibers.items()}
        print('  fibers by h',sorted(Counter(labels.values()).items()),
              'excluded lines',line_kernels(n,labels),'minimum trits',n)


def transfer(batch):
    for word,a,b in ghost(list(batch),11933):
        (h,tau),c = batch[word]
        assert head(a)[0] == 10206 and head(b)[0] == 11664
        aa = power(a[10206:],8,270)
        bb = power(b[11664:],7,270)
        assert head([(v+c*u)%3 for u,v in zip(aa,bb)]) == (h-162,c*tau%3)
    return len(batch)


groups, depths, raw = parents()
print('128 parent words agree, 80 ties')
census(groups,depths)
items = [(w+('0211022' if raw[w][1][0]==1 else '0122011')+'00'+c+c,(result,int(c)))
         for w,result in depths.items() for c in '12']
with ThreadPoolExecutor(4) as pool:
    total = sum(pool.map(transfer,[dict(items[j::4]) for j in range(4)]))
assert total == 160
print(total,'transfers verified with signed coefficients')
for h,count in sorted(Counter(h for h,_ in depths.values()).items()):
    print('h',h,'J/d',Fraction(h-162,10206),'parents',count)
