"""RR23. Evaluate grid equations directly on regenerated residual keys."""
from itertools import product as tuples
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit("usage: python3 -B verify.py directory-of-residual-keys")

root = Path(__file__).resolve().parent
ops = run_path(str(root.parent/'rr21/review/check.py'))
pack, product, insert = (ops[k] for k in ('pack','product','insert'))


def grid_equations(p):
    m = len(p)//2
    u,v = p[:m],p[m:]
    x = u[0]
    target = [x,-x,x,0,0,u[5],x]+[-t for t in v[7:]]
    target[8] += x
    target[11] -= v[7]
    target[14] -= v[8]+x
    if m==18:
        target[17] -= v[9]
    target.extend([x,0,x,0,0,0,-x,*v[7:]])
    assert len(target)==len(p)
    return [(t-s)%3 for t,s in zip(p,target)]+[((u[5]-v[7])**2-1)%3]


def quotient_basis(points):
    # Old representatives extend independently of the new variables.
    m = len(points[0])//2
    offsets = [-2187,-729,-243,-81,-27,*range(0,37,3)]
    cols = {'Z':[1]*len(points)}
    for i,col in enumerate(zip(*points)):
        cols['UV'[i//m]+str(offsets[i%m])] = col
    if m==18:
        cols['a'] = [(-v)%3 for v in cols['U36']]
    rows = (root.parent/'rr21/forecast.txt').read_text().split('cut 24')[0]
    for line in rows.splitlines():
        if line and line[0].isdigit():
            for name in line.split('|')[1].split():
                if name!='-':
                    yield int(line.split()[0]),monomial(cols,[] if name=='1' else name.split('*'))
    if m==18:
        for power,i,j,z in tuples((1,2),range(3),range(3),range(2)):
            factors = ['a']*power+['U18']*i+['U27']*j+['Z']*z
            yield len(factors),monomial(cols,factors)


def monomial(cols,names):
    v = pack(cols['Z'])
    for name in names:
        v = product(v,pack(cols[name]))
    return v


def readings(points):
    # K is the image of the grid ideal on the residual sites.
    # Coordinate field equations and x²-1 vanish identically.
    linear = {}
    for col in zip(*points):
        insert(linear,pack(col))
    *forms,quad = map(pack,zip(*map(grid_equations,points)))
    C,K = {},{}
    one = ((1<<len(points))-1,0)
    frontier = [insert(C,one)]
    growth = []
    candidates = list(quotient_basis(points))
    for d in range(10):
        if d==1:
            growth = [v for f in forms if (v:=insert(K,f))]
        elif d>=2:
            growth = [v for u in growth for w in linear.values()
                      if (v:=insert(K,product(u,w)))]
            if d==2 and (v:=insert(K,quad)):
                growth.append(v)
        if d:
            frontier = [v for u in frontier for w in linear.values()
                        if (v:=insert(C,product(u,w)))]
        assert all(not insert(C,v) for v in K.values())
        augmented = K.copy()
        for degree,v in candidates:
            if degree==d:
                assert not insert(C,v) and insert(augmented,v)
        assert len(augmented)==len(C)
        yield len(C),len(C)-len(K)
        if len(K)==len(points):
            return
    raise AssertionError('residual ranks did not stabilize')


forecast = (root/'forecast.txt').read_text().splitlines()
review = (root/'review/expected.txt').read_text().splitlines()
raw = (root/'carry/expected.txt').read_text().lower().splitlines()
old = (root.parent/'rr22/forecast.txt').read_text().splitlines()[5:]
previous = [list(map(int,line.split())) for line in old]
for cut in (33,36):
    name = 'cut '+str(cut)
    i = next(j for j,s in enumerate(forecast) if s.startswith(name+' '))
    j = review.index(name)
    assert forecast[i]==name+' '+review[j+1] and forecast[i+1]==review[j+2]
    assert review[j+1] in raw and review[j+2] in raw and review[j+3]=='joint conflicts 0'
    start = review.index('d H_G H_R H_X defect',j)+1
    rows = [list(map(int,line.split())) for line in forecast[i+3:i+3+len(previous)+2]]
    for d in range(5):
        assert rows[d][:5]==list(map(int,review[start+d].split()))
    keys = (Path(sys.argv[1])/f'{cut}.txt').read_text().splitlines()
    assert len(keys)==len(set(keys))==rows[-1][2]
    assert all(len(k)==2*(cut//3+6) and set(k)<={'0','1','2'} for k in keys)
    ranks = list(readings([tuple(map(int,k)) for k in keys]))
    for d,(index,g,r,h,c,e) in enumerate(rows):
        assert index==d
        assert (r,c)==ranks[min(d,len(ranks)-1)]
        # Recompute the next grid and product benchmark from the prior cut.
        factors = [previous[min(k,len(previous)-1)] for k in (d,d-1,d-2) if k>=0]
        assert g==sum(p[1] for p in factors)
        assert c+e==sum(p[4] for p in factors) and h==g+r-c
    assert rows[-1][3]==int(review[j+1].split()[3])==rows[-2][3]+1
    print('cut',cut,'direct residual and defect dimensions',ranks,'saturation',rows[-1][0])
    previous = rows
