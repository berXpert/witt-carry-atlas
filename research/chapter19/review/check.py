"""Degree tests on normalized seven-unit histories. Run from any directory."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from math import prod
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

with redirect_stdout(StringIO()):
    rows = run_path(str(Path(__file__).resolve().parents[2] /
                        'chapter18/small-model/review/check.py'))['rows']


def reduce_column(pivots, column):
    for i in range(len(column)):
        b = column[i]
        if b:
            if i not in pivots:
                pivots[i] = [x*b%3 for x in column]
                return False
            column = [(x-b*y)%3 for x,y in zip(column,pivots[i])]
    return True


def test(sample,n):
    points = sorted(set(p[:n] for p,h in sample))
    targets = {d:[int(h==d) for p,h in sample] for d in (378,396,402)}
    degrees = {}
    pivots = {}
    ranks = []
    for k in range(2*n+1):
        for e in product(range(3),repeat=n):
            if sum(e)!=k:
                continue
            col = [prod(x**a for x,a in zip(p,e))%3 for p,h in sample]
            reduce_column(pivots,col)
        for d,target in targets.items():
            if reduce_column(pivots.copy(),target):
                degrees.setdefault(d,k)
        ranks.append(len(pivots))
        if len(pivots)==len(points):
            break
    assert ranks[-1]==len(points)
    return ranks,[degrees.get(d) for d in targets]


def certificates(s,sample):
    depths = dict(sample)
    assert all(depths[p]==h for p,h in sample)
    for (u,v,r,t,_,_),h in sample:
        assert (s+s*v+u)**2%3 == (h==378)
        assert t*((v if s==1 else 1+u)-r-t)%3 == (h==402)
    if s==1:
        plus,minus = ['002100','221000'],['020100','200000']
    else:
        plus,minus = ['010120','012000','020200','022000','111100','221210'],[]
    weights = {tuple(map(int,p)):1 if p in plus else -1 for p in plus+minus}
    assert sum(weights.values())%3 == 0
    assert all(sum(w*p[i] for p,w in weights.items())%3 == 0 for i in range(6))
    for d in (378,396,402):
        assert sum(w for p,w in weights.items() if depths[p]==d)%3 != 0


expected = {
    (1,2):([1,3,6,8,9],[2,4,4]),
    (1,4):([1,5,14,16],[2,2,2]),
    (1,6):([1,6,15,16],[2,2,2]),
    (2,2):([1,3,4],[2,None,None]),
    (2,4):([1,5,8],[2,2,2]),
    (2,6):([1,6,8],[2,2,2]),
}
for s in (1,2):
    certificates(s,rows[s])
    for n in (2,4,6):
        result = test(rows[s],n)
        print(s,n,result)
        assert result == expected[s,n]
