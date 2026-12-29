"""RR17. Six linear identities on the RR11 projection force the line labels."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

root = Path(__file__).resolve().parents[2]
with redirect_stdout(StringIO()):
    rr = run_path(str(root/'rr11/review/check.py'))
R, buckets, span = rr['R'], rr['buckets'], rr['span']
groups = [b for b in rr['B'] if b[1]]
F, signs = range(3), (1,2)
assert len(groups)==12 and len(span)==61


def label(p):
    return p[11] if p[0]!=p[15] and p[20] else (p[14]+p[29])%3


# Intercept along the fixed direction, whether or not u=0 is available.
for g in groups:
    lines = set()
    for p,b in zip(R,buckets):
        if g!=b:
            continue
        intercept = p[:14]+(0,)+p[15:29]+((p[14]+p[29])%3,)
        lines.add((label(p),intercept))
    assert len(lines)==len({a for a,_ in lines})==len({v for _,v in lines})==3


def identities(y):
    # y contains u times the line label, summed with weights in each group.
    def E(x,w):
        return y[x,x,w]
    def O(x,h):
        return y[x,3-x,x*h%3]
    return [O(1,h)-O(2,h) for h in F] + [
        O(x,0)+sum(E(x,w) for w in F) for x in signs
    ] + [sum(w*E(x,w) for x,w in product(signs,F))]


for row in span.values():
    values = {g:0 for g in groups}
    for p,b,v in zip(R,buckets,row):
        if b[1]:
            values[b] += v*p[14]*label(p)
    assert all(total%3==0 for total in identities(values))
print('12 groups with 3 line labels each, 6 identities on 61 residual basis rows')


def check(k):
    occupied = [g for g in groups if g[0]!=g[1] or (k*g[0]+g[2])%3]
    assert len(occupied)==10
    # Expand identities for B,C on the ten individual unit label assignments.
    columns = []
    for g in occupied:
        x,s,w = g
        moments = (0,k*x+w) if x==s else (-x,-w)
        columns.append([t%3 for m in moments for t in identities(
            {b:m if b==g else 0 for b in groups})])
    equations = [row for row in zip(*columns) if any(row)]
    assert rr['rank'](equations)==7
    actual = {z for z in product(F,repeat=10)
              if all(rr['pair'](row,z)==0 for row in equations)}
    expected = {tuple(x*(l if x==s else (0,a,b)[x*w%3])%3 for x,s,w in occupied)
                for l,a,b in product(F,repeat=3)}
    assert len(expected)==27 and actual==expected
    print('kappa',k,'rank 7, 27 of 59049 labels survive')


for k in F:
    check(k)
