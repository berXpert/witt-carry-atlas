"""Optimize positive commutators while preserving the cycle 38 controls."""
import sys
from functools import lru_cache
sys.path.insert(0,'../mid38')
import blocks

previous=blocks.direct
power=blocks.power

@lru_cache(None)
def direct(k,n):
    # Old direct choice, positive cubes and both degree assignments.
    best=(previous(k,n)[0],('old',))
    if n%3==0:best=min(best,(3*direct(k,n//3)[0],('cube',)))
    u,v={'H':'KS','K':'HS','S':'HK'}[k]
    for a in range(1,n):
        b=n-a
        x=power(n//a+1)*direct(u,a)[0]
        y=power(n//b+1)*direct(v,b)[0]
        best=min(best,(x+y,('bracket',a,u,v)))
    return best

@lru_cache(None)
def pulse(k,n,c=1):
    length,plan=direct(k,n)
    if plan[0]=='old':
        # The inherited construction for sign + uses direct() internally.
        _,d=previous(k,n)
        if not d:word=blocks.recipe(k,n,c)
        else:
            p,q=blocks.factors(k,d)
            if c==2:p,q=q,p
            word=''.join(blocks.recipe(z,t,j)*(power(n//t+1)-1) for z,t,j in reversed(p))
            word+=''.join(blocks.recipe(*u) for u in q)
    elif plan[0]=='cube':
        word=pulse(k,n//3,3-c if k=='K' else c)*3
    else:
        _,a,u,v=plan
        b=n-a
        U,V=pulse(u,a),pulse(v,b)
        r,s=power(n//a+1),power(n//b+1)
        if c==2:U,V,r,s=V,U,s,r
        word=V*(s-1)+U*(r-1)+V+U
    assert len(word)==length
    return word

def install():
    blocks.shared.cache_clear()
    blocks.direct=direct
    blocks.pulse=pulse

def digits(i):
    s=0
    while i:
        s+=i%3
        i//=3
    return s

if __name__=='__main__':
    widths=(3,4,8,12,24,42,81,243,729)
    prior={m:blocks.total(m)[0] for m in widths}
    install()
    for m in widths:
        print('pairs',m,prior[m],*blocks.total(m))
    for n in (12,42,121,364,729):
        print('primitive',n,*(direct(k,n)[0] for k in 'HKS'))
    for i in range(1,730):
        for k in 'HKS':assert direct(k,i)[0]>=14*i*digits(i)
    print('digit bound checked',729*3)
