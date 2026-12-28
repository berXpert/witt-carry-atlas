"""Exploratory four-entry bounds, independent of the signs of nonzero entries."""
from ast import literal_eval
from fractions import Fraction as Q
from itertools import product, combinations
from pathlib import Path

if not __debug__:
    raise RuntimeError("assertions required")


def terms(t):
    a,b,c,d,e,f = t
    active = [bool(x) for x in t]
    pairs = [(i,5-i) for i in range(3)]
    h = sum(active[i] and active[j] for i,j in pairs)
    witnesses = 0
    for i,j in pairs:
        remaining = [p for p in pairs if p!=(i,j)]
        for k,l in product(*remaining):
            witnesses += active[i] and active[j] and not active[k] and not active[l]
    blanks = sum(not any(x) for x in combinations(active,4))
    good = (a*f-b*e+c*d)%3!=0
    lines = 4*(not good)+36*(not any(t))
    lower1 = h-2*(h*(h-1)//2)
    lower2 = Q(witnesses,4)
    upper = Q(blanks,15)
    assert max(lower1,lower2)<=int(h==1)<=good
    assert upper>=int(not any(t))
    assert lines<=4-4*max(lower1,lower2)+36*upper
    return lower1,lower2,upper,lines


for t in product(range(3),repeat=6):
    terms(t)
rows = list(map(literal_eval,Path(__file__).with_name('entries.txt').read_text().splitlines()))
print('panel rows lower1 lower2 zero_upper margin line_upper actual_lines')
for panel in (23,24):
    data = [terms(r[-1]) for r in rows if r[0]==panel]
    a,b,c,lines = map(sum,zip(*data))
    margin = max(a,b)-9*c
    bound = 4*(len(data)-margin)
    assert lines<=bound<4*len(data)
    print(panel,len(data),a,b,c,margin,bound,lines)
