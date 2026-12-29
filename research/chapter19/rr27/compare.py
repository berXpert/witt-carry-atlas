"""Match the census to the review and count distinct translated minima."""
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B compare.py census-directory')
tmp = Path(sys.argv[1])
here = Path(__file__).resolve().parent
old = here.parent/'rr26'


def checked(script, expected):
    args = sys.argv
    sys.argv = [str(script),str(tmp/'51.txt'),str(old/'witness.txt')]
    output = StringIO()
    with redirect_stdout(output):
        result = run_path(str(script))
    sys.argv = args
    assert output.getvalue()==expected.read_text(),script
    return result


def keys(name, n):
    rows = (tmp/name).read_text().splitlines()
    data = {tuple(map(int,r)) for r in rows}
    assert len(rows)==len(data)==n
    return data


review = checked(here/'review/check.py',here/'review/expected.txt')
assert review['full']==keys('pairs.txt',2520)
raw = keys('54.txt',576)
assert {p[:23]+p[24:47]+((-p[23]-p[35]+p[31])%3,(p[47]+p[23]+p[35]-p[31])%3)
        for p in raw}==review['witness']
print('ghost and chart keys agree for 2520 sites and 576 witness rows')
rr26 = checked(old/'classify.py',old/'expected.txt')
heights = Counter((p[:-2],p[-1]) for p in review['full'])
options = {p:tuple(b for b in range(3) if heights[p,b]==3) for p in rr26['R']}
allowed = [F for F in rr26['seen'] if all(options[p] for p in F)]
assert len(allowed)==2916
assert all((F<=rr26['eligible'])==all(options[p] for p in F) for F in rr26['seen'])
print('parent minima',len(rr26['seen']),'admitting lines',len(allowed))

# Different parent sets give different supports. Within each, compare all
# nine shifts on just the 22 parents with more than one available line.
total = 0
common = None
for F in allowed:
    fixed = {p for p in F if options[p]==(0,)}
    free = sorted(F-fixed)
    assert len(fixed)==170 and all(not (p[22]+p[45])%3 and not (p[0]+p[23])%3
                                   for p in fixed)
    shifts = {tuple((u*(p[22]+p[45])+v*(p[0]+p[23]))%3 for p in free)
              for u,v in product(range(3),repeat=2)}
    assert len(shifts)==9
    for shift in shifts:
        assert all(b in options[p] for p,b in zip(free,shift))
    total += len(shifts)
    compulsory = {(p,0) for p in fixed}
    compulsory.update((p,0) for i,p in enumerate(free) if all(z[i]==0 for z in shifts))
    common = compulsory if common is None else common & compulsory
assert total==26244 and not common
print('distinct minima',total,'common sites',len(common)*3)
