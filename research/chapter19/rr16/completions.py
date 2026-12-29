"""Recompute the full 37-site line geometry of the 72 RR16 witnesses."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

if not __debug__:
    raise RuntimeError('enable assertions')

here = Path(__file__).resolve().parent
source = Path(sys.argv[1]) if len(sys.argv)>1 else here/'groups/check.py'
build = run_path(str(source))['build']
grid = {tuple(map(int,p)):h=='32808' for p,h,_,_ in
        (s.split() for s in (here.parent/'rr8/image/rows.txt').read_text().splitlines())}
d = (0,)*14+(1,)+(0,)*14+(2,)


def base(p):
    return tuple((a-p[14]*b)%3 for a,b in zip(p,d))


def test(rows,k):
    cells = defaultdict(set)
    for p in set().union(*rows):
        label = (p[0],(p[5]-p[22])%3,p[8]) if grid[p] else (p[0],p[15],p[20])
        cells[grid[p],label].add(p)
    assert len(cells)==16
    assert len({base(p) for cell in cells.values() for p in cell})==16
    counts = Counter()
    for (on_grid,(x,s,w)),cell in cells.items():
        origin, = {base(p) for p in cell}
        counts[on_grid,len(cell)] += 1
        if len(cell)==2:
            p,r = cell
            third = tuple((-a-b)%3 for a,b in zip(p,r))
            assert base(third)==origin and third not in cell
            assert (third in grid)==bool(on_grid or s!=x or w==0)
            counts['on' if third in grid else 'off'] += 1
    assert (counts[True,3],counts[True,2],counts[False,3],counts[False,2])==(2,4,3,7)
    assert counts['off']==(2 if k else 4)
    return counts['on'],counts['off']


seen = set()
for i,label in enumerate(('01','18','26')):
    results = Counter()
    for k,signs in product(range(3),product((1,2),repeat=3)):
        rows = build(i,k,signs)
        seen.add(frozenset().union(*rows))
        results[test(rows,k)] += 1
    print(label,'pair completions (on, off) and counts',sorted(results.items()))
assert len(seen)==72
print('joint supports distinct across the 72 cases:',len(seen))
