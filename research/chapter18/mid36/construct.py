"""Positive words for the first post-midpoint coefficient."""
from functools import lru_cache
from random import Random
from low import old, move, walk, prefix_table, seeds
from itertools import product

# Letters give p/ell. Choose q=z if z!=0 and q=1 otherwise.
primitives={
    ('H',1):'111111121121111111211',
    ('H',2):'211221121111211112111',
    ('K',1):'122112112112111111211',
    ('K',2):'122111212121111111211',
    ('H',0):'211221111211211112111',
    ('K',0):'211221111211211112111',
    ('S',1):'21112121112111',
}

@lru_cache(None)
def recipe(k,i,c):
    if i==1:return primitives[k,c]
    if i%3==0:
        return recipe(k,i//3,(-c)%3 if k=='K' else c)*3
    u,v={'H':'KS','S':'HK','K':'HS'}[k]
    a=i//2
    U=recipe(u,a,1)
    V=recipe(v,i-a,1)
    if not c:return U*3+V*3
    return V*2+U*2+V+U if c==1 else U*2+V*2+U+V

def expand(l,z,raw):
    pairs=[]
    for c in raw:
        p=l*int(c)%3
        z=(z-p)%3
        pairs.append((p,z or 1))
    return tuple(pairs)

def action(l,z,v,u,w):
    for p,q in w:
        v=move(v,l,z,p,q)
        z=(z-p)%3
        u=tuple(p*l*(1+q*z)*a%3 for a in u)
    return z,v,u

# Test the complete first-order matrices, including the column
# orthogonal to the constant sparse input.
def matrix(raw):
    z=k=a=b=c=d=0
    for p in map(int,raw):
        z=(z-p)%3
        k=(k+p)%3
        c,d=(c+p*a)%3,(d+p*b)%3
        e=int(z!=0)
        a,b=(a+p+e*k)%3,(b+e)%3
    assert not z and not k
    return a,b,c,d

def checks():
    for (k,c),raw in primitives.items():
        direction={'H':(1,0,0,-1),'K':(0,-1,1,0),'S':(0,1,1,0)}[k]
        assert matrix(raw)==tuple(c*t%3 for t in direction)
        for l in (1,2):
            w=expand(l,0,raw)
            assert action(l,0,(1,0),(1,2),w)==(0,(1,0),(1,2))
    for l in (1,2):
        assert len({action(l,0,(1,0),(1,2),expand(l,0,'111'*i))[1] for i in range(8)})==8

def cost(m):
    return 41+sum(len(recipe(k,i,0)) for i in range(1,m+1) for k in 'HK')

def construct(table,data,t,v,u,n):
    X,Y=t
    l,z=X[0],Y[0]
    m=len(X)-1
    e=(int(any(v)),0)
    for j in range(8):
        suffix=expand(l,0,'111'*j+'1'*(-z*l%3))
        a,b,d=action(l,0,e,u,suffix)
        if b==v:break
    assert (a,b)==(z,v) and action(l,0,e,d,suffix)[2]==u
    target=old['undo'](t,suffix)
    pad=n-(cost(m)-41)-18-len(suffix)
    assert pad>=0
    tail=expand(l,pad*l%3,'1'*pad)
    start=next(w for (zz,r,s),w in table.items()
               if zz==pad*l%3 and action(l,zz,r,s,tail)==(0,e,d))
    word=list(start+tail)
    jet=old['from_seed'](l,m,tuple(word))[0]
    for i in range(1,m+1):
        for h,k in enumerate('HK'):
            c=l*(target[h][i]-jet[h][i])%3
            block=expand(l,0,recipe(k,i,c))
            jet=walk(jet,block)
            word.extend(block)
        assert all(a[:i+1]==b[:i+1] for a,b in zip(jet,target))
    word=tuple(word)+suffix
    assert len(word)==n
    assert old['from_seed'](l,m,word)==(t,v)
    jet0,v0=old['from_seed'](l,m,word[:2])
    assert action(l,jet0[1][0],v0,data[l,word[:2]],word[2:])==(z,v,u)
    return str(3-l)+''.join(str(c) for pair in word for c in pair)

if __name__=='__main__':
    data=seeds()
    rng=Random(36)
    checks()
    for m in (4,5,6,7,8,12,24,42):
        print('length bound',m,cost(m))
    for l in (1,2):
        table=prefix_table(data,l)
        for m in range(4,9):
            t=((l,)+tuple(rng.randrange(3) for i in range(m)),
               tuple(rng.randrange(3) for i in range(m+1)))
            for j,(v,u) in enumerate([((0,0),(0,1)),((1,2),(2,0)),((2,1),(1,2))]):
                w=construct(table,data,t,v,u,cost(m)+j)
            print('checked',l,m,3)
