"""RR25. Evaluate grid equations directly on regenerated residual keys."""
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
    if m==24:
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


forecast = (root/'forecast.txt').read_text().splitlines()
review = (root/'review/expected.txt').read_text().splitlines()
raw = (root/'carry/expected.txt').read_text().lower().splitlines()
old = (root.parent/'rr24/forecast.txt').read_text().split('cut 45 trials')[1].splitlines()[3:]
previous = [list(map(int,line.split())) for line in old]
profiles = {}
for cut in (48,51,54):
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
    ranks = list(readings(points))
    profiles[cut] = ranks
    if cut==51:
        parents = points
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


# A sufficient set of parents with free a at b=0. Exclude the
# special chart and all twelve exceptional mixed parents.
def shared(p):
    x,s,w = p[0],p[23],p[28]
    if p[2]==0:
        return False
    return w!=0 or (p[37]-s*x*p[14])%3!=p[45]


core = [p for p in parents if shared(p)]
assert len(core)==384
assert [c for _,c in readings(core)]==[c for _,c in profiles[51]]
print('384-parent compatibility check passed')

# Five-point linear witness from the formal note.
witness = set()
for p in parents:
    if p[0]==p[23]==1 and p[4] and not p[14] and p[37] in (0,1):
        w,D = p[28],p[37]
        if w and D:
            continue
        witness.add((D,w,p[22],(p[22]+p[45])%3))
assert witness=={(0,0,0,2),(0,1,2,0),(0,2,2,0),(1,0,0,1),(1,0,0,2)}
print('five-point witness passed')


def kernel(Cboth, K, offset, other):
    # Rank of paired evaluations modulo K supported on just one copy,
    # minus rank on the other copy. This is the other ideal's image.
    span = Cboth.copy()
    for a,b in K.values():
        insert(span,(a<<offset,b<<offset))
    return len(span)-len(K)-len(other)


# Replace the offset-51 pair by zero and deduplicate. Compare both
# ideal sums using the joint evaluation on the two residual lists.
zero = sorted({p[:22]+(0,)+p[23:45]+(0,) for p in parents})
assert len(zero)==708 and list(readings(zero))==profiles[48]
kernels = []
for d,((C,K),(A,B),(both,_)) in enumerate(zip(
        readings(parents,True),readings(zero,True),readings(parents+zero,True))):
    kernels.append((kernel(both,K,len(zero),A),kernel(both,B,0,C)))
print('cut 51 comparison kernels',kernels)
assert kernels==[(int(d in (1,2)),0) for d in range(11)]
for d,(_,K) in enumerate(readings(parents,True)):
    if d in (1,2):
        assert insert(K.copy(),pack(p[22] for p in parents))


def defect_profile(cut):
    return [c for _,c in profiles[cut]]


def coefficients(path,cut):
    block = (root.parent/path).read_text().split(f'cut {cut} trials')[1]
    return [list(map(int,s.split())) for s in block.splitlines()[3:] if s[0].isdigit()]


prior = coefficients('rr24/forecast.txt',45)
e36 = coefficients('rr23/forecast.txt',36)
for table in (prior,e36):
    assert [p[5] for p in table if p[5] or p[0]<2]==[0,0,2,6,7,4,1]
assert defect_profile(48)==[p[4] for p in prior[:11]]
assert defect_profile(51)==[c+int(d in (1,2)) for d,c in enumerate(defect_profile(48))]
assert defect_profile(54)==[sum(defect_profile(51)[max(0,d-2):d+1]) for d in range(13)]
assert all(row[5]==0 for row in previous)
print('E36 = E45, E54 = 0')
