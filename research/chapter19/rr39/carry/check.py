"""RR39. Check raw ghosts and count graph lifts without a transformed census."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path
from subprocess import check_output
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py /path/to/ghost')

root = Path(__file__).resolve().parents[2]
prior = root/'rr25/carry'
log = StringIO()
with redirect_stdout(log):
    old = run_path(str(prior/'check.py'))
assert log.getvalue()==(prior/'expected.txt').read_text()


def chart(line):
    word,x,s,_,h,c = line.split()
    x,s,h,c = map(int,(x,s,h,c))
    text = check_output([sys.argv[1]],input=f'{word} 10992 2\n',text=True)
    a,b = [list(map(int,v)) for v in text.split()]
    assert len(a)==len(b)==10993
    A,B = a[6561:6619],b[10935:10993]
    assert A[55:57]==B[55:57]==[0,0]
    if h==32808:
        assert (A[57]+B[57])%3==0 and B[3]==(-x)%3
        return 'grid',x,s,None
    if h==32814 or (h==32805 and x!=s):
        assert A[51]==B[51]==A[57]==B[57]==0
        return 'special' if h==32814 else 'opposite',x,s,None

    D = (B[27]-s*x*A[27])%3
    pair = ((A[57]-x*A[51]*A[27])%3,(B[57]-x*B[51]*A[27])%3)
    if h==32805:
        assert x==s and (A[51],B[51])==(3-x,x)
        assert A[45]==D and pair==(D,(-D)%3)
        return 'equal',x,s,D
    assert not A[51] and B[51] and pair==(0,0)
    return 'zero',x,s,(D,B[51])


with ThreadPoolExecutor(6) as pool:
    labels = Counter(pool.map(chart,old['words']))
assert labels==old['labels']
print('Raw RR25 hypotheses and offset 57 identities passed for',sum(labels.values()),'words')

# Only the grid gains a pivot. On the residual the new parameter is silent.
m = 18
sizes,hist = Counter(),Counter()
for (kind,x,s,label),n in labels.items():
    if kind=='grid':
        p = m
    elif kind in ('special','opposite'):
        p = 5
    elif kind=='zero' and label==(s,s):
        p = 2
    else:
        p = 3
    orientations = 1 if kind=='zero' else 2
    sites = orientations*3**p
    sizes[kind] += sites
    hist[n*(2//orientations)*3**(m-p)] += sites

trials = 2*3**m*sum(labels.values())
assert trials==sum(f*n for f,n in hist.items())
assert sum(sizes.values())==sum(hist.values())
print('Cut 57')
print('Sites',sorted(sizes.items()))
print('Fiber size and frequency',sorted(hist.items()))
print('Trials',trials,'sites',sum(hist.values()),'fiber loss',trials-sum(hist.values()))
