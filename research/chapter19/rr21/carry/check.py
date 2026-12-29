"""RR21. Verify raw coefficient hypotheses and count parameter charts."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv) != 2:
    raise SystemExit('usage: python3 -B check.py /path/to/ghost (enable assertions)')

raw = run_path(str(Path(__file__).resolve().parents[2]/'rr6/decoder/check.py'))
words = [r for r in raw['ROWS'].read_text().splitlines() if int(r.split()[4]) >= 32805]
assert len(words) == len({r.split()[0] for r in words}) == 56
units = (1, 2)
labels = defaultdict(set)
depth = Counter()

with ThreadPoolExecutor(6) as pool:
    for word,x,s,h,c,a,b in pool.map(raw['parent'], words):
        depth[h] += 1
        A,B = raw['jet'](a,6561), raw['jet'](b,10935)
        raw['certify'](A,B,x,s,h,c)
        U,V = (dict(zip(raw['OFF'],v)) for v in (A,B))
        if h == 32808:
            assert V[3] == -x%3 and (U[0]-V[6])%3
            sums = {9:x,18:-V[6],27:-V[9]-x}
            assert all((U[j]+V[j]-sums.get(j,0))%3 == 0 for j in range(3,28,3))
            labels['grid',x,s].add(None)
            continue
        assert all(U[j] == V[j] == 0 for j in (3,6,12,15,21,24))
        if h == 32814:
            assert U[0] == V[9] == x and U[9] == U[18] == 0
            assert (x-V[18])%3 == 2 and U[27] == -x%3
            labels['special',x,s].add(None)
        elif h == 32805 and x != s:
            assert U[9] == -x%3 and V[9] == x and (U[18]+V[18])%3 == 0
            assert (U[27]+V[27]+x)%3 == 0
            labels['opposite',x,s].add(None)
        else:
            assert U[9] == V[9] == U[18] == V[18] == 0
            labels['equal' if h == 32805 else 'zero',x,s].add((V[27]-s*x*U[27])%3)

assert len(labels) == 12
for x in units:
    assert labels['grid',x,x] == labels['special',x,x] == {None}
    assert labels['opposite',x,3-x] == {None}
    assert labels['equal',x,x] == {0,x}
    for s in units:
        assert labels['zero',x,s] == {0,1,2}
print('Raw hypotheses verified per depth', *sorted(depth.items()))
for cut in (27,24):
    free = cut//3-1
    # One chart per (type,x,s). Each surviving label selects a parallel
    # copy at 27. At 24 the label and final free coordinate disappear.
    sizes = Counter()
    for (kind,x,s),ds in labels.items():
        if kind == 'grid':
            sizes[kind] += 2 * 3**free
        else:
            choices = {'special':6,'opposite':6,'equal':2,'zero':1}[kind]
            sizes[kind] += choices * (3*len(ds) if cut == 27 else 1)
    trials = len(words)*2*3**free
    sites = sum(sizes.values())
    print('Cut', cut, *sorted(sizes.items()))
    print('Trials', trials, 'sites', sites, 'fiber loss', trials-sites)
