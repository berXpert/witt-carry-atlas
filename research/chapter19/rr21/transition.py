"""Check the post-forecast basis transition and missing cubic on charts."""
from pathlib import Path
from predict import data, add, mul, insert

if not __debug__:
    raise RuntimeError('enable assertions')

bases = {24:set(),27:set()}
for row in Path(__file__).with_name('forecast.txt').read_text().splitlines():
    if row.startswith('cut '):
        cut = int(row.split()[1])
    if ' | ' in row and row[0].isdigit():
        left,right = row.split(' | ')
        d,_,_,size,_ = map(int,left.split())
        terms = [] if right=='-' else right.split()
        assert len(terms)==size
        for m in terms:
            t = () if m=='1' else tuple(sorted(m.split('*')))
            assert len(t)==d and t not in bases[cut]
            bases[cut].add(t)

short = {tuple(sorted(t+('Z',)*i)) for i in range(2)
         for t in [(),('U0',),('U9',),('U18',),('U18','U18')]}
assert short==bases[24]
box = {tuple(sorted(t+('U27',)*i)) for i in range(3) for t in short}
assert bases[27]==box-{('U0','U27','U27'),('U0','U27','U27','Z')}

p,linear,_ = data(27)
x,w,a,b,c,u,v = (p[k] for k in ['U-2187','V0','U0','U9','V9','U27','V27'])
for g in (w,x):
    span = {}
    for f in linear:
        insert(span,f)
    assert not insert(span,g)
T = add((-1,u),(1,v),(1,c))
P = mul(T,add((1,T),(-1,x)))
rhs = add((1,mul(w,add((2,mul(u,u)),(-1,P),(1,mul(b,u))))),
          (1,mul(x,mul(add((1,b),(1,c)),a))))
assert rhs == mul(a,mul(u,u))
print('RR21 basis transition and exceptional cubic passed')
