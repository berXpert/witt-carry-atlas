"""RR24. Recompute raw series through 45. Count fibers without transformed jets."""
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
    text = check_output([sys.argv[1]],input=f'{word} 10980 2\n',text=True)
    a,b = [list(map(int,v)) for v in text.split()]
    assert len(a)==len(b)==10981
    A,B = raw['jet'](a,6561), raw['jet'](b,10935)
    raw['certify'](A,B,x,s,h,c)
    U,V = (dict(zip(raw['OFF'],v)) for v in (A,B))
    for j in range(28,46):
        if j%3 == 0:
            continue
        assert not a[6561+j] and not b[10935+j]
    for j in range(30,46,3):
        U[j],V[j] = a[6561+j],b[10935+j]
    if h == 32808:
        assert V[3] == -x%3 and (U[0]-V[6])%3
        sums = {9:x,18:-V[6],27:-V[9]-x,36:-V[12],45:-V[15]}
        assert all((U[j]+V[j]-sums.get(j,0))%3 == 0 for j in range(3,46,3))
        return 'grid',x,s,None
    assert all(U[j] == V[j] == 0 for j in (3,6,12,15,21,24,30,33,39,42))
    if h == 32814:
        assert U[0] == V[9] == x and U[9] == U[18] == 0
        assert (x-V[18])%3 == 2 and U[27] == -x%3
        assert not U[36] and not U[45]
        return 'special',x,s,None
    if h == 32805 and x != s:
        assert U[9] == -x%3 and V[9] == x and (U[18]+V[18])%3 == 0
        assert (U[27]+V[27]+x)%3 == 0
        assert all((U[j]+V[j])%3 == 0 for j in (36,45))
        return 'opposite',x,s,None
    assert U[9] == V[9] == U[18] == V[18] == 0
    assert U[36] == V[36] == 0
    d = (V[27]-s*x*U[27])%3
    assert U[45] == (d if h==32805 else 0) and V[45] == -U[45]%3
    return 'equal' if h == 32805 else 'zero',x,s,d


with ThreadPoolExecutor(6) as pool:
    labels = Counter(pool.map(chart,words))
expected = set()
for x in (1,2):
    expected.update([('grid',x,x,None),('special',x,x,None),('opposite',x,3-x,None)])
    expected.update(('equal',x,x,d) for d in (0,x))
    expected.update(('zero',x,s,d) for s in (1,2) for d in range(3))
assert set(labels)==expected
print('Raw supports and chart conditions through 45 verified on',len(words),'words')
print('Raw labels per chart and words per label',sorted(Counter(
    (k[0],n) for k,n in labels.items()).items()))

for cut in (39,42,45):
    m = cut//3-1
    active = 3+int(cut==45)
    sizes,hist = Counter(),Counter()
    for (kind,x,s,d),n in labels.items():
        pivots = dict(grid=m,special=active,opposite=active,equal=1,zero=1)[kind]
        orientations = 1 if kind=='zero' else 2
        sites = orientations*3**pivots
        sizes[kind] += sites
        hist[n*(2//orientations)*3**(m-pivots)] += sites
    trials = len(words)*2*3**m
    assert sum(k*n for k,n in hist.items()) == trials
    print('Cut',cut)
    print('Sites',sorted(sizes.items()))
    print('Fiber size and frequency',sorted(hist.items()))
    print('Trials',trials,'sites',sum(hist.values()),'fiber loss',trials-sum(hist.values()))
