"""RR39. Evaluate grid equations directly on regenerated residual keys."""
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
    if m>=21:
        target[20] -= v[10]
    if m>=24:
        target[23] += v[7]-v[11]
    target.extend([x,0,x,0,0,0,-x,*v[7:]])
    assert len(target)==len(p)
    return [(t-s)%3 for t,s in zip(p,target)]+[((u[5]-v[7])**2-1)%3]


def readings(points, spaces=False):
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

    for d in range(15):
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
        yield (C.copy(),K.copy()) if spaces else (len(C),len(C)-len(K))
        if len(K)==len(points):
            return
    raise AssertionError('residual ranks did not stabilize')


def keys(cut):
    lines = (Path(sys.argv[1])/f'{cut}.txt').read_text().splitlines()
    assert len(lines)==len(set(lines))==2520
    assert all(len(k)==2*(cut//3+6) and set(k)<={'0','1','2'} for k in lines)
    return [tuple(map(int,k)) for k in lines]


child = keys(57)
parent = [p[:24]+p[25:-1] for p in child]
assert sorted(parent)==sorted(keys(54))
for p in child:
    assert (p[24],(p[24]+p[-1])%3)==(
        p[22]**2*(p[20]-p[14])%3,p[0]*(p[22]+p[47])*p[14]%3)

forecast = (root/'forecast.txt').read_text().splitlines()
review = (root/'review/expected.txt').read_text().splitlines()
raw = (root/'carry/expected.txt').read_text().lower().splitlines()
j = review.index('cut 57')
assert forecast[0]=='cut 57 '+review[j+1] and forecast[1]==review[j+2]
assert review[j+1] in raw and review[j+2] in raw and review[j+3]=='joint conflicts 0'
start = review.index('d H_G H_R H_X defect',j)+1
rows = [list(map(int,s.split())) for s in forecast[3:]]
old = (root.parent/'rr25/forecast.txt').read_text().split('cut 54 trials')[1]
prior = [list(map(int,s.split())) for s in old.splitlines()[3:]]
assert len(rows)==len(prior)+2==39
assert review[j+4]==f'grid {rows[-1][1]} residual {len(child)}'


# Post-freeze quadratic certificate on the residual.
for p in child:
    f = grid_equations(p)
    assert (p[8]*p[14]+f[1]*(p[0]-p[2]+p[14]-p[20]+p[24])
            -f[22]*p[49]+f[25]*p[20])%3==0

# Post-freeze bases. Z reads as 1 and shifts degree.
v,h,a,u = [pack(p[i] for p in child) for i in (14,23,24,8)]
def basis(g,degree,with_v):
    for i in range(2):
        for j in range(1+with_v):
            w = product(g,v) if j else g
            for k in range(3):
                if i+j+k==degree:
                    yield w
                w = product(w,h)


# Independently generate BOTH ideals in observed coordinates. No graph
# formula enters the elimination. Keep the ordering of the paired sites.
before,after = list(readings(parent,True)),list(readings(child,True))
for d,(index,g,r,hx,c,old_c,loss,gain,e) in enumerate(rows):
    assert index==d
    C,K = before[min(d,len(before)-1)]
    D,W = after[min(d,len(after)-1)]
    assert len(D)==r and len(D)-len(W)==c
    assert len(C)-len(K)==old_c==prior[min(d,len(prior)-1)][4]
    if d<=4:
        assert rows[d][:5]==list(map(int,review[start+d].split()))
        assert prior[d][:5]==list(map(int,review[-5+d].split()))
    M = W.copy()
    for p in C.values():
        insert(M,p)
    assert all(not insert(D,p) for p in M.values())
    assert all(not insert(W,p) for p in K.values())
    assert old_c-(len(M)-len(W))==loss and len(D)-len(M)==gain
    L = K.copy()
    for p in basis(product(u,v),d-2,True):
        assert not insert(C,p) and not insert(W,p) and insert(L,p)
    assert len(L)-len(K)==loss
    for p in basis(a,d-1,False):
        assert not insert(D,p) and insert(M,p)
    assert len(M)==len(D)
    factors = [prior[min(k,len(prior)-1)] for k in (d,d-1,d-2) if k>=0]
    assert g==sum(p[1] for p in factors)
    assert c+e==sum(p[4] for p in factors) and hx==g+r-c
assert rows[-1][3]==int(review[j+1].split()[3])==rows[-2][3]+1
print('RR39 graph, loss and gain bases, counts and all 39 forecast rows passed')
