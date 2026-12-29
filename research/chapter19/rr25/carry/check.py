"""RR25. Recompute raw series through 54. Count fibers without transformed jets."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from runpy import run_path
from subprocess import check_output
import sys

if not __debug__ or len(sys.argv) != 2:
    raise SystemExit("usage: python3 -B check.py /path/to/ghost (enable assertions)")

raw = run_path(str(Path(__file__).resolve().parents[2]/'rr6/decoder/check.py'))
words = [r for r in raw['ROWS'].read_text().splitlines() if int(r.split()[4]) >= 32805]
assert len(words) == len({r.split()[0] for r in words}) == 56


def chart(line):
    word,x,s,_,h,c = line.split()
    x,s,h,c = map(int,(x,s,h,c))
    text = check_output([sys.argv[1]],input=f'{word} 10989 2\n',text=True)
    a,b = [list(map(int,v)) for v in text.split()]
    assert len(a)==len(b)==10990
    A,B = raw['jet'](a,6561), raw['jet'](b,10935)
    raw['certify'](A,B,x,s,h,c)
    U,V = (dict(zip(raw['OFF'],v)) for v in (A,B))
    for j in range(28,55):
        if j%3 == 0:
            continue
        assert not a[6561+j] and not b[10935+j]
    for j in range(30,55,3):
        U[j],V[j] = a[6561+j],b[10935+j]
    if h == 32808:
        assert V[3] == -x%3 and (U[0]-V[6])%3
        sums = {9:x,18:-V[6],27:-V[9]-x,36:-V[12],45:-V[15],54:V[6]-V[18]}
        assert all((U[j]+V[j]-sums.get(j,0))%3 == 0 for j in range(3,55,3))
        return 'grid',x,s,None
    assert all(U[j] == V[j] == 0 for j in (3,6,12,15,21,24,30,33,39,42,48))
    if h == 32814:
        assert U[0] == V[9] == x and U[9] == U[18] == 0
        assert (x-V[18])%3 == 2 and U[27] == -x%3
        assert not U[36] and not U[45]
        assert not U[51] and not V[51] and (U[54]+V[18])%3==0
        return 'special',x,s,None
    if h == 32805 and x != s:
        assert U[9] == -x%3 and V[9] == x and (U[18]+V[18])%3 == 0
        assert (U[27]+V[27]+x)%3 == 0
        assert all((U[j]+V[j])%3 == 0 for j in (36,45))
        assert not U[51] and not V[51] and (U[54]+V[54]+V[18])%3==0
        return 'opposite',x,s,None
    assert U[9] == V[9] == U[18] == V[18] == 0
    assert U[36] == V[36] == 0
    d = (V[27]-s*x*U[27])%3
    assert U[45] == (d if h==32805 else 0) and V[45] == -U[45]%3
    if h==32805:
        assert (U[51],V[51])==(3-x,x) and d in (0,x)
        return 'equal',x,s,d
    assert not U[51] and V[51] in (1,2)
    if d==V[51]:
        assert d==s and (V[54]-s*x*U[54])%3==0
    return 'zero',x,s,(d,V[51])


with ThreadPoolExecutor(6) as pool:
    labels = Counter(pool.map(chart,words))
expected = Counter()
units = (1,2)
for x in units:
    expected['grid',x,x,None] = 4
    expected['special',x,x,None] = 2
    expected['opposite',x,3-x,None] = 2
    for d in (0,x):
        expected['equal',x,x,d] = 2
    for s in units:
        for pair in ((0,3-s),(s,3-s),(s,s),(3-s,s)):
            expected['zero',x,s,pair] = 2
assert labels==expected
print('Raw supports and chart conditions through 54 verified on 56 words')
print('Raw labels per chart and words per label',sorted(Counter(
    (k[0],n) for k,n in labels.items()).items()))

for cut in (48,51,54):
    m = cut//3-1
    sizes,hist = Counter(),Counter()
    groups = Counter()
    for (kind,x,s,label),n in labels.items():
        if cut==48 and kind=='zero':
            label = label[0]
        groups[kind,x,s,label] += n
    for (kind,x,s,label),n in groups.items():
        if kind=='grid':
            p = m
        elif kind in ('special','opposite'):
            p = 4 + int(cut==54)
        elif cut<54:
            p = 1
        elif kind=='zero' and label==(s,s):
            p = 2
        else:
            p = 3
        o = 1 if kind=='zero' else 2
        sites = o*3**p
        sizes[kind] += sites
        hist[n*(2//o)*3**(m-p)] += sites
    trials = len(words)*2*3**m
    assert sum(k*n for k,n in hist.items()) == trials
    print('Cut',cut)
    print('Sites',sorted(sizes.items()))
    print('Fiber size and frequency',sorted(hist.items()))
    print('Trials',trials,'sites',sum(hist.values()),'fiber loss',trials-sum(hist.values()))
