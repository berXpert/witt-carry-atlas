"""RR18. Necessary constraints on the residual omissions via the RR11 projection."""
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
R, groups = rr['R'], rr['buckets']
span = rr['span']
F, units = range(3), (1,2)
assert len(span)==61 and len(R)==132


def bucket(x,j,h):
    return x,x*j%3,x*h%3


def seconds(v):
    return {g:sum(a*p[14]**2 for a,p,b in zip(v,R,groups) if b==g)%3
            for g in rr['B'] if g[1]}


matrix = []
for v in span.values():
    n = seconds(v)
    matrix.append(list(n.values()))
    for j in units:
        delta = [(n[bucket(1,j,h)]-n[bucket(2,j,h)])%3 for h in F]
        assert len(set(delta))==1
        if j==2:
            assert delta[0]==rr['pair'](v,rr['readings'][0])
assert rr['rank'](matrix)==8
print('61 projected basis rows, rank 8 on 12 second moments, both differences constant')


def line(x,j,h,l,t1,t2):
    g = bucket(x,j,h)
    z = x*(l if j==1 else (0,t1,t2)[h])%3
    return {i for i,(p,b) in enumerate(zip(R,groups)) if b==g and
            (p[11] if j==2 and h else p[14]+p[29])%3==z}


for j,h,l,t1,t2 in product(units,F,F,F,F):
    pair = set()
    for x in units:
        pts = line(x,j,h,l,t1,t2)
        if j==1 and h:
            assert {p[14] for i,p in enumerate(R) if i in pts}==set(F)-{(-x*(1+l))%3}
            assert len(pts)==2
        else:
            assert len(pts)==3
        pair.update(pts)
    if len(pair)==6:
        assert not rr['insert'](span.copy(),[int(i in pair) for i in range(len(R))])
print('all 27 label choices, forced omissions and paired full-line shifts checked')

trials = kept = 0
for k in F:
    # The three opposite-sign omissions are unrestricted by these equations.
    candidates = 27*(1 if k==0 else 9)
    surviving = 27*(1 if k==0 else sum((a+b)%3==0 for a,b in product(F,repeat=2)))
    cases = 3*8*27
    trials += cases*candidates
    kept += cases*surviving
    print('kappa',k,'cases',cases,'physical tuples per case',candidates,'projection bound',surviving)
print('total physical tuples',trials,'upper bound',kept)
