"""RR24. Evaluate grid equations directly on regenerated residual keys."""
from ast import literal_eval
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
    if m>=18:
        target[17] -= v[9]
    if m==21:
        target[20] -= v[10]
    target.extend([x,0,x,0,0,0,-x,*v[7:]])
    assert len(target)==len(p)
    return [(t-s)%3 for t,s in zip(p,target)]+[((u[5]-v[7])**2-1)%3]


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

    for d in range(12):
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
        yield C.copy(),K.copy()
        if len(K)==len(points):
            return
    raise AssertionError('residual ranks did not stabilize')


forecast = (root/'forecast.txt').read_text().splitlines()
review = (root/'review/expected.txt').read_text().splitlines()
raw = (root/'carry/expected.txt').read_text().lower().splitlines()
old = (root.parent/'rr23/forecast.txt').read_text().split('cut 36 trials')[1].splitlines()[3:]
previous = [list(map(int,line.split())) for line in old]
gains = literal_eval(forecast[0].split(') ')[1])
for cut in (39,42,45):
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
    points = [tuple(map(int,k)) for k in keys]
    spaces = list(readings(points))
    ranks = [(len(C),len(C)-len(K)) for C,K in spaces]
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


def zero_shift(p):
    # w nonzero and equal signs isolate the 24 affected-chart points.
    if p[0]==p[21] and p[26]:
        assert p[20]==(p[35]-p[14])%3 and (p[20]+p[41])%3==0
        return p[:20]+(0,)+p[21:41]+(0,)
    return p


def kernel(Cboth, K, offset, other):
    # Rank of paired evaluations modulo K supported on just one copy,
    # minus rank on the other copy. This is the other ideal's image.
    span = Cboth.copy()
    for a,b in K.values():
        insert(span,(a<<offset,b<<offset))
    return len(span)-len(K)-len(other)


zero = list(map(zero_shift,points))
assert len(set(zero))==708 and sum(x!=y for x,y in zip(points,zero))==12
control = list(readings(zero))
kernels = []
for d,(Cboth,_) in enumerate(readings(points+zero)):
    if d>10:
        break
    C,K = spaces[min(d,len(spaces)-1)]
    A,B = control[min(d,len(control)-1)]
    assert [len(C)-len(A),len(K)-len(B)]==gains[min(d,len(gains)-1)]
    kernels.append((kernel(Cboth,K,len(zero),A),kernel(Cboth,B,0,C)))
assert kernels==[(int(d in (2,3)),)*2 for d in range(11)]


def witnesses(p):
    x,s,w,r,u,v,a = p[0],p[21],p[26],p[5],p[14],p[35],-p[20]
    P = (v*w+(u+x)*r-(x+s)*w)%3
    L = a*(r-w)%3
    return P,L


for p,q in zip(points,zero):
    P,L = witnesses(p)
    assert (P+L)%3==0 and witnesses(q)==(P,0)
for d in (2,3):
    for pts,K in ((points,spaces[d][1]),(zero,control[d][1])):
        assert insert(K.copy(),pack(witnesses(p)[0] for p in pts))
print('actual and control comparison kernel dimensions',kernels)
