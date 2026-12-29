"""RR2 parent replay. Stdout is the tie table, stderr the census."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
from runpy import run_path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError('enable assertions')

support = run_path(str(Path(__file__).resolve().parents[3]/'chapter18/support/check.py'))
A = (162,216,234,240,242)
B = (324,378,396,402,404)
LIMIT = 1296


def ghosts():
    words = [''.join(w) for w in product('12', repeat=9)]
    requests = ''.join(f'{w} 485 2\n' for w in words)
    rows = check_output([sys.argv[1]], text=True, input=requests).splitlines()
    assert len(rows) == len(words) == 512
    for w,row in zip(words,rows):
        a,b = [tuple(map(int,v)) for v in row.split()]
        assert len(a) == len(b) == 486
        assert all(i in A or not v for i,v in enumerate(a[:243]))
        assert all(i in B or not v for i,v in enumerate(b[:405]))
        yield w,a,b


def mul(a,b,n):
    out = defaultdict(int)
    for i,u in a.items():
        for j,v in b.items():
            if i+j < n:
                out[i+j] += u*v
    return {i:v%3 for i,v in out.items() if v%3}


def graph(a,b):
    # Use every parent coefficient, independently of the slot recursion.
    s = b[324]
    g = {i:s*(u+v)%3 for i,(u,v) in enumerate(zip(a,b)) if (u+v)%3}
    raw = {i:u for i,u in enumerate(a) if u}
    aa = mul(raw,raw,486)
    e = {i:(s*v-aa.get(i,0))%3 for i,v in enumerate(b) if (s*v-aa.get(i,0))%3}
    assert min(g) == 162 and min(e,default=486) >= 378
    g2 = mul(g,g,LIMIT)
    g5 = mul(mul(g2,g2,LIMIT),g,LIMIT)
    h = Counter(mul(g5,g2,LIMIT))
    h.update(mul(g5,e,LIMIT))
    h.update({3*i:v for i,v in e.items() if 3*i < LIMIT})
    return min((i for i,v in h.items() if v%3), default=LIMIT)


def ties():
    sparse = {w:(a,b) for w,a,b in support['histories'](4)}
    assert len(sparse) == 512
    for w,a,b in ghosts():
        aa,bb = tuple(a[i] for i in A), tuple(b[i] for i in B)
        assert sparse[w] == (aa,bb)
        if not bb[0]:
            continue
        digits = ''.join(f'{u}{v}' for u,v in zip(aa[1:],bb[1:]))
        h = graph(a,b)
        index = support['first'](*sparse[w])
        if index is None:
            assert h >= 1215
        else:
            assert h == (1134,1188,1206,1212,1214)[index]
        yield w,aa[0],bb[0],digits,h


def report(*args):
    print(*args,file=sys.stderr)


rows = list(ties())
assert len(rows) == 352
for row in rows:
    print(*row)
report('512 parents, 352 ties, censored',sum(h==LIMIT for *_,h in rows))
for h,n in sorted(Counter(row[-1] for row in rows).items()):
    if h < LIMIT:
        report('h',h,'parents',n,'conditional J/d',Fraction(h-486,30618))
for x,s in product((1,2),repeat=2):
    sector = [(w,p,h) for w,u,v,p,h in rows if (x,s)==(u,v)]
    report('signs',x,s,'words',len(sector),'depths',sorted(Counter(h for w,p,h in sector).items()))
    for k in range(1,5):
        fs = defaultdict(list)
        for w,p,h in sector:
            fs[p[:2*k]].append((w,h))
        conflicts = [min((a,b,p) for a,b in combinations(ws,2) if a[1]!=b[1])
                     for p,ws in fs.items() if len({h for w,h in ws})>1]
        report(' pairs',k,'points',len(fs),'missing',3**(2*k)-len(fs),
               'multiplicities',sorted(Counter(map(len,fs.values())).items()),
               'mixed',len(conflicts),'first',min(conflicts,default=None))
