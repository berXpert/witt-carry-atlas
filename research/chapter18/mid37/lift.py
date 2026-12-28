"""Descending degrees, swapping two alternatives around one shorter lift."""
from functools import lru_cache
from itertools import product
from random import Random
import sys
sys.path.insert(0,'../mid36')
from construct import expand, action, recipe, seeds, prefix_table, old, walk

@lru_cache(None)
def cost(k,i):
    if i==1:return 14 if k=='S' else 21
    if i%3==0:return 3*cost(k,i//3)
    a,b={'H':'KS','K':'HS','S':'HK'}[k]
    return 3*(cost(a,i//2)+cost(b,i-i//2))

def groupings(i,adaptive):
    n=1
    while 3**n<=i:n+=1
    def groups(h):
        if h==n:
            yield ()
            return
        lengths=(min(n-h,1+h//2),) if adaptive else range(1,n-h+1)
        for b in lengths:
            t=3**(n-h-b)
            d=((i//t)%3**b)*t
            for rest in groups(h+b):
                yield ((d,) if d else ())+rest
    yield from groups(0)

def first(k,d):
    return k if len(d)%2 else {'H':'K','K':'H'}[k]

def bound(k,d):
    s=cost(first(k,d),d[0])
    for t in d[1:]:s=2*s+cost('S',t)
    return 2*s

forced=False
@lru_cache(None)
def plan(k,i):
    best=(10**30,()) if forced else (cost(k,i),())
    for d in groupings(i,forced):
        best=min(best,(bound(k,d),d))
    return best

def block(k,i,c):
    length,d=plan(k,i)
    if not d:return recipe(k,i,c)
    u=first(k,d)
    P,Q=recipe(u,d[0],0),recipe(u,d[0],1)
    for t in d[1:]:
        V=recipe('S',t,1)
        P,Q=Q+V+P,P+V+Q
    word=Q*c+P*(2-c)
    assert len(word)==length
    return word

def total(m):
    return 41+sum(plan(k,i)[0] for i in range(1,m+1) for k in 'HK')

def construct(data,table,t,v,u,n):
    X,Y=t
    l,z=X[0],Y[0]
    m=len(X)-1
    e=(int(any(v)),0)
    for j in range(8):
        suffix=expand(l,0,'111'*j+'1'*(-z*l%3))
        a,b,d=action(l,0,e,u,suffix)
        if b==v:break
    assert (a,b)==(z,v) and action(l,0,e,d,suffix)[2]==u
    pad=n-(total(m)-41)-18-len(suffix)
    assert pad>=0
    tail=expand(l,pad*l%3,'1'*pad)
    pre=next(w for (zz,r,s),w in table.items()
             if zz==pad*l%3 and action(l,zz,r,s,tail)==(0,e,d))
    word=list(pre+tail)
    jet=old['from_seed'](l,m,tuple(word))[0]
    # Undo the suffix and all still-unassigned default blocks.
    wanted=old['undo'](t,suffix)
    goals={}
    indices=list(product(range(1,m+1),'HK'))
    for i,k in reversed(indices):
        goals[i,k]=wanted
        wanted=old['undo'](wanted,expand(l,0,block(k,i,0)))
    for i,k in indices:
        target=goals[i,k]
        h=int(k=='K')
        after=walk(jet,expand(l,0,block(k,i,0)))
        c=l*(target[h][i]-after[h][i])%3
        raw=expand(l,0,block(k,i,c))
        jet=walk(jet,raw)
        assert jet[h][:i+1]==target[h][:i+1]
        word.extend(raw)
    word=tuple(word)+suffix
    assert len(word)==n
    assert old['from_seed'](l,m,word)==(t,v)
    jet0,v0=old['from_seed'](l,m,word[:2])
    assert action(l,jet0[1][0],v0,data[l,word[:2]],word[2:])==(z,v,u)
    return word

if __name__=='__main__':
    data=seeds()
    tables={l:prefix_table(data,l) for l in (1,2)}
    for m in [4,8,12,24,42,3,9,27,81,243,729]:
        previous=41+sum(cost(k,i) for i in range(1,m+1) for k in 'HK')
        print('length',m,previous,total(m))
    for row in open('controls.txt'):
        if row.startswith('word'):continue
        a,b,c,d=map(lambda s:tuple(map(int,s)),row.split()[-4:])
        l=a[0]
        n=total(len(a)-1)
        for extra in (0,1,7):
            construct(data,tables[l],(a,b),c,d,n+extra)
        print('hole',l,len(a)-1,n)
    rng=Random(37)
    for l in (1,2):
        a=(l,)+tuple(rng.randrange(3) for i in range(12))
        b=tuple(rng.randrange(3) for i in range(13))
        for extra,v,r in [(0,(1,2),(0,1)),(3,(0,0),(1,2))]:
            construct(data,tables[l],(a,b),v,r,total(12)+extra)
        print('random',l,12,2)
    forced=True
    plan.cache_clear()
    t=((1,)+(0,)*12,(1,)+(2,)*12)
    construct(data,tables[1],t,(2,2),(1,1),total(12))
    print('adaptive',12,total(12))
