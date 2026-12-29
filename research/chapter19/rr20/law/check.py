"""RR20. Check grid symmetry and evaluate the analytic incidence law."""
from collections import Counter
from fractions import Fraction
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")

root = Path(__file__).resolve().parents[2]
image = {}
for line in (root/'rr8/image/rows.txt').read_text().splitlines():
    key, depth, *_ = line.split()
    p = tuple(map(int, key))
    assert len(p)==30 and p not in image
    image[p] = int(depth)
assert len(image)==26376
assert all(image[tuple(-t%3 for t in p)]==h for p,h in image.items())
print('negation preserves all 26376 observations and depths')

N = 2008846980
grid_size = 4*3**8


def probability(p,h):
    x,s,w = p[0],p[15],p[20]
    if h==32808:
        return Fraction(14,grid_size)
    if h==32814:
        return Fraction(0)
    if x==s:
        return Fraction(4,21)
    if w:
        return Fraction(5,18)
    return Fraction(0) if (p[14]+p[29])%3 else Fraction(5,6)


table = Counter((h,probability(p,h)) for p,h in image.items())
assert sum(n for (h,f),n in table.items() if h==32808)==grid_size
for grid,cost in [(True,14),(False,23)]:
    assert sum(n*f for (h,f),n in table.items() if (h==32808)==grid)==cost
print('depth probability sites supports-per-site')
for (h,f),n in sorted(table.items()):
    assert 0<=f<1 and (N*f).denominator==1
    print(h,f,n,N*f)
print('unused sites',sum(n for (_,f),n in table.items() if not f))
