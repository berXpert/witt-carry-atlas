"""Compare the frozen forecast with the audit and a second dimension formula."""
from ast import literal_eval
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")

root = Path(__file__).resolve().parent
forecast = (root/'forecast.txt').read_text().splitlines()
review = (root/'review/expected.txt').read_text().splitlines()
raw = (root/'carry/expected.txt').read_text().splitlines()
assert raw[-1].lower()==forecast[0] and raw[-2].lower()==forecast[1]
assert forecast[:2] == review[:2] and 'joint conflicts 0' in review
assert 'grid RR8 parents 26244 shapes [(((0, 0), (1, 2), (2, 1)), 26244)]' in review
assert 'residual RR8 parents 132 shapes [(((0, 0),), 132)]' in review
rows = [list(map(int,line.split())) for line in forecast[5:]]
observed = review[review.index('d H_G H_R H_X defect')+1:]
assert len(observed)==7 and len(rows)==21
for i,line in enumerate(observed):
    assert rows[i][:5] == list(map(int,line.split()))

# In the direct sum formula the two new summands live only on G27.
old = (root.parent/'rr9/dimensions.txt').read_text().splitlines()
grid, joint = {}, {}
for line in old[1:]:
    d,g,_,h,*_ = map(int,line.split())
    grid[d],joint[d] = g,h
audit = (root.parent/'rr9/review/expected.txt').read_text().splitlines()
residual, gaps = audit[audit.index('pooled grid 26244 remaining 132')+1].split(
    'residual alone ')[1].split(' gap ')
residual,gaps = map(literal_eval,(residual,gaps))
for i,(d,g,r,h,c,e) in enumerate(rows):
    assert i==d
    gain = grid.get(d-1,0)+grid.get(d-2,0)
    assert g==grid[min(d,18)]+gain and h==joint[min(d,18)]+gain
    assert r==residual[min(d,6)] and c==gaps[min(d,6)]==g+r-h
    assert c+e==sum(gaps[max(0,d-2):d+1])
assert rows[-1][3]==78864
print('RR22 audit matched through degree six and direct sum through saturation')
