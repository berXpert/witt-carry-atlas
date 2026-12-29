"""RR22. Recompute raw series through 30. Count fibers without transformed jets."""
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
    text = check_output([sys.argv[1]],input=f'{word} 10965 2\n',text=True)
    a,b = [list(map(int,v)) for v in text.split()]
    assert len(a)==len(b)==10966
    A,B = raw['jet'](a,6561), raw['jet'](b,10935)
    raw['certify'](A,B,x,s,h,c)
    U,V = (dict(zip(raw['OFF'],v)) for v in (A,B))
    assert a[6589:6591]==b[10963:10965]==[0,0]
    if h == 32808:
        assert V[3] == -x%3 and (U[0]-V[6])%3
        sums = {9:x,18:-V[6],27:-V[9]-x}
        assert all((U[j]+V[j]-sums.get(j,0))%3 == 0 for j in range(3,28,3))
        assert (a[6591]+b[10965])%3 == 0
        return 'grid',x,s,None
    assert a[6591] == b[10965] == 0
    assert all(U[j] == V[j] == 0 for j in (3,6,12,15,21,24))
    if h == 32814:
        assert U[0] == V[9] == x and U[9] == U[18] == 0
        assert (x-V[18])%3 == 2 and U[27] == -x%3
        return 'special',x,s,None
    if h == 32805 and x != s:
        assert U[9] == -x%3 and V[9] == x and (U[18]+V[18])%3 == 0
        assert (U[27]+V[27]+x)%3 == 0
        return 'opposite',x,s,None
    assert U[9] == V[9] == U[18] == V[18] == 0
    return 'equal' if h == 32805 else 'zero',x,s,(V[27]-s*x*U[27])%3


with ThreadPoolExecutor(6) as pool:
    labels = Counter(pool.map(chart,words))
expected = set()
for x in (1,2):
    expected.update([('grid',x,x,None),('special',x,x,None),('opposite',x,3-x,None)])
    expected.update(('equal',x,x,d) for d in (0,x))
    expected.update(('zero',x,s,d) for s in (1,2) for d in range(3))
assert set(labels)==expected
print('Raw supports and chart conditions through 30 verified on',len(words),'words')
print('Raw labels per chart and words per label',sorted(Counter(
    (k[0],n) for k,n in labels.items()).items()))

sizes,hist = Counter(),Counter()
for (kind,x,s,d),n in labels.items():
    # Number of free parameter trits and whether orientation is visible.
    pivots = dict(grid=9,special=2,opposite=2,equal=1,zero=1)[kind]
    orientations = 1 if kind=='zero' else 2
    sites = orientations*3**pivots
    sizes[kind] += sites
    hist[n*(2//orientations)*3**(9-pivots)] += sites
trials = len(words)*2*3**9
assert sum(k*n for k,n in hist.items()) == trials
print('Sites',sorted(sizes.items()))
print('Fiber size and frequency',sorted(hist.items()))
print('Trials',trials,'sites',sum(hist.values()),'fiber loss',trials-sum(hist.values()))
