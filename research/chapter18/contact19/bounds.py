"""Check the scaled Laurent truncation and earlier decoder budgets."""
from runpy import run_path

if not __debug__:
    raise RuntimeError('enable assertions')
p=run_path('../cost18/algebra.py')
assert p['low'](p['S']-p['delayed'],486,4373)=={}
print('Delay expansion below 6r passed')
for j,N in enumerate([1249,3766,11290,33862,101578,304726,914170,2742502],4):
    r=3**j
    bound=N-14*r
    assert 2*bound<3*r and bound+1<=5*r//3-1
    print(2*j+1,r,bound)
