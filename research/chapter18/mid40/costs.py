"""Allow the certified nilpotent powers as leaves in cycle 39 optimization."""
import sys
from functools import lru_cache
from itertools import product
sys.path.append('../mid39')
import recursive as old
from clocks import loops
from check import matrix, slope
from construct import recipe
from blocks import power
b=old.blocks
previous=old.previous

@lru_cache(None)
def leaves(r):
    t=3**r
    rows=[(tuple(q*e**r%3 for q in (a,c,d)),w) for (a,c,d,e),w in loops.items()]
    out={}
    for (x,A),(y,B) in product(rows,repeat=2):
        M=tuple((i+j)%3 for i,j in zip(x,y))
        for k,z in [('H',(1,0,0)),('K',(0,2,1)),('S',(0,1,1))]:
            for sign in (1,2):
                if M==tuple(sign*i%3 for i in z):
                    cand=(len(A+B)*t,A,B)
                    if (k,sign) not in out or cand<out[k,sign]:out[k,sign]=cand
    return out

@lru_cache(None)
def direct(k,n,c=1):
    best=previous(k,n)[0],('old',)
    r=0
    while 3**(r+1)<2*n+1:r+=1
    if 3**(r+1)==2*n+1:
        best=min(best,(leaves(r)[k,c][0],('leaf',r)))
    if n%3==0:
        best=min(best,(3*direct(k,n//3,3-c if k=='K' else c)[0],('cube',)))
    u,v={'H':'KS','K':'HS','S':'HK'}[k]
    for a in range(1,n):
        h=n-a
        cost=power(n//a+1)*direct(u,a)[0]+power(n//h+1)*direct(v,h)[0]
        best=min(best,(cost,('bracket',a,u,v)))
    return best

@lru_cache(None)
def pulse(k,n,c=1):
    length,plan=direct(k,n,c)
    if plan[0]=='leaf':
        r=plan[1]
        _,A,B=leaves(r)[k,c]
        raw=A*3**r+B*3**r
    elif plan[0]=='old':
        # The old balanced recipe and grouping use the same previous() function.
        _,d=previous(k,n)
        if not d:raw=recipe(k,n,c)
        else:
            p,q=b.factors(k,d)
            if c==2:p,q=q,p
            raw=''.join(recipe(z,t,j)*(power(n//t+1)-1) for z,t,j in reversed(p))
            raw+=''.join(recipe(*u) for u in q)
    elif plan[0]=='cube':
        raw=pulse(k,n//3,3-c if k=='K' else c)*3
    else:
        _,a,u,v=plan
        h=n-a
        U,V=pulse(u,a),pulse(v,h)
        r,s=power(n//a+1),power(n//h+1)
        if c==2:U,V,r,s=V,U,s,r
        raw=V*(s-1)+U*(r-1)+V+U
    assert len(raw)==length
    return raw

def mu(n):
    t=2*n
    s=0
    while t:
        q,r=divmod(t,3)
        t=q+(r==2)
        s+=r!=0
    return s

if __name__=='__main__':
    old.install()
    widths=(3,4,8,12,24,42,81,243,729)
    prior={m:b.total(m)[0] for m in widths}
    b.direct=direct
    b.pulse=pulse
    b.shared.cache_clear()
    for m in widths:print('pairs',m,prior[m],*b.total(m))
    identity=[(1,0,0,1)]+[(0,0,0,0)]*42
    for n in range(1,730):
        for k in 'HKS':
            assert direct(k,n)[0]>=3*n*mu(n)
            if n<=42:slope(matrix(pulse(k,n),42),identity,n,k,1)
    print('signed weight',729*3,'slopes',42*3)
    for n in (4,13,40,121,364):
        for k in 'HKS':
            print('pulse',n,k,old.direct(k,n)[0],direct(k,n)[0])
