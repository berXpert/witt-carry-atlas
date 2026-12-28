"""Direct truncated matrix tests of all block directions."""
from construct import primitives
from functools import lru_cache

ZERO=(0,0,0,0)
ID=(1,0,0,1)
LENGTH=43

def multiply(U,V):
    out=[[0]*4 for _ in range(min(LENGTH,len(U)+len(V)-1))]
    for i,(a,b,c,d) in enumerate(U):
        for j,(A,B,C,D) in enumerate(V[:LENGTH-i]):
            v=out[i+j]
            v[0]+=a*A+b*C
            v[1]+=a*B+b*D
            v[2]+=c*A+d*C
            v[3]+=c*B+d*D
    return tuple(tuple(u%3 for u in v) for v in out)

def product(*matrices):
    val=(ID,)
    for m in matrices:val=multiply(val,m)
    return val

@lru_cache(None)
def check(k,i,c):
    if i==1:
        R=(ID,)
        z=0
        for p in map(int,primitives[k,c]):
            z=(z-p)%3
            e=int(z!=0)
            R=multiply(((1,0,p,1),(p*(1+e),e,0,0)),R)
    elif i%3==0:
        T=check(k,i//3,(-c)%3 if k=='K' else c)
        R=product(T,T,T)
    else:
        u,v={'H':'KS','S':'HK','K':'HS'}[k]
        U=check(u,i//2,1)
        V=check(v,i-i//2,1)
        if c==0:R=product(V,V,V,U,U,U)
        if c==1:R=product(U,V,U,U,V,V)
        if c==2:R=product(V,U,V,V,U,U)
    direction={'H':(1,0,0,-1),'K':(0,-1,1,0),'S':(0,1,1,0)}[k]
    assert R[:i]==(ID,)+(ZERO,)*(i-1)
    assert R[i]==tuple(c*t%3 for t in direction)
    return R

for i in range(1,43):
    for k in 'HKS':
        for c in ((1,) if k=='S' else (0,1,2)):check(k,i,c)
print('verified',check.cache_info().currsize,'matrix directions through degree 42')
