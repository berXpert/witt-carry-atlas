"""RR23. Predict from the four old charts and the new free coordinates."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")


def box(signs,trits):
    p = [1]
    for size in [2]*signs+[3]*trits:
        q = [0]*(len(p)+size-1)
        for i,c in enumerate(p):
            for j in range(size):
                q[i+j] += c
        p = q
    return p


def at(p,d):
    return p[d] if 0<=d<len(p) else 0


def through(p,d):
    return sum(p[:max(d+1,0)])


def shifted(p,d):
    return at(p,d-1)+at(p,d-2)


# Recompute the old R and defect symbolically, with no transformed rows.
old = run_path(str(Path(__file__).resolve().parents[1]/'rr21/predict.py'))
out = StringIO()
with redirect_stdout(out):
    old['predict'](27)
residual, cost = [], []
for line in out.getvalue().splitlines():
    if line[0].isdigit():
        d,_,h,c,_ = map(int,line.split('|')[0].split())
        assert d==len(cost)
        residual.append(h)
        cost.append(c)
assert residual[-1]==residual[-2] and not cost[-1]
sector = box(2,2)
overlap = box(1,2)  # homogenizer to power at most one, two ternary variables
print('opposite compatibility',*overlap)
for cut in (33,36):
    m = cut//3-1
    grid = box(2,m)
    trials = 112*3**m
    split = 3 if cut==36 else 1
    scale = 3**(m-9)
    hist = [(4,sum(grid)), (4374*scale//split,72*split),
            (13122*scale,24),(26244*scale,24),(52488*scale,12)]
    sites = sum(n for k,n in hist)
    assert sum(k*n for k,n in hist)==trials
    print('cut',cut,'trials',trials,'sites',sites,'fiber loss',trials-sites)
    print('fiber size and frequency',hist)
    print('d grid residual joint defect correction')
    for d in range(len(grid)):
        g = through(grid,d)
        r = residual[min(d,len(residual)-1)]
        delta = at(cost,d)
        if cut==36:
            r += 2*(through(sector,d-1)+through(sector,d-2))
            delta += shifted(overlap,d)
        correction = at(cost,d)+shifted(cost,d)-delta
        print(d,g,r,g+r-delta,delta,correction)
    assert g+r-delta==sites
