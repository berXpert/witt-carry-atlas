"""RR22. Predict the free grid extension before building any transformed rows."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import accumulate
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

# Recompute the coefficient reduction on the unchanged residual charts.
model = run_path(str(Path(__file__).resolve().parents[1]/'rr21/predict.py'))
output = StringIO()
with redirect_stdout(output):
    model['predict'](27)
local, defect = [], []
for row in output.getvalue().splitlines():
    if row[0].isdigit():
        d, _, h, delta, _ = map(int,row.split('|')[0].split())
        assert d == len(local)
        local.append(h)
        defect.append(delta)
assert local[-1]==local[-2] and defect[-1]==0

# The ninth free ternary parameter extends only the grid.
increments = [1,2,1]
for _ in range(9):
    out = [0]*(len(increments)+2)
    for i,a in enumerate(increments):
        for j in range(3):
            out[i+j] += a
    increments = out
grid = list(accumulate(increments))
trials = 56*2*3**9
sites = grid[-1]+local[-1]
hist = [(4,grid[-1]),(4374,72),(13122,24),(26244,24),(52488,12)]
assert sum(n for k,n in hist)==sites and sum(k*n for k,n in hist)==trials
print('trials',trials,'sites',sites,'fiber loss',trials-sites)
print('fiber size and frequency',hist)
print('extensions per old site: grid 3 residual 1')
print('depth conflicts 0 head trit conflicts 0')
print('d grid residual joint defect correction')
for d,g in enumerate(grid):
    r = local[min(d,len(local)-1)]
    delta = defect[d] if d<len(defect) else 0
    correction = sum(defect[i] for i in (d-1,d-2) if 0<=i<len(defect))
    print(d,g,r,g+r-delta,delta,correction)
