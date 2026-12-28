"""Bit-sliced polynomial matrices and actual sparse controls."""
from blocks import (build, schedule, pulse, shared, family, total, lift)
from random import Random
from functools import lru_cache
from pathlib import Path
from construct import seeds, prefix_table, old, expand, action, walk

# Two bit planes for positive and negative trits. Both columns share a word.
def plus(a,b,mask):
    x,y=a
    u,v=b
    z=mask^(x|y)
    w=mask^(u|v)
    return (x&w)|(z&u)|(y&v),(y&w)|(z&v)|(x&u)

@lru_cache(64)
def matrix(raw,m):
    lane=m+1
    mask=(1<<(2*lane))-1
    shifted=mask^1^(1<<lane)
    X,Y=(1,0),(1<<lane,0)
    z=0
    for p in raw:
        z=(z-int(p))%3
        u=X if p=='1' else X[::-1]
        Y=plus(Y,u,mask)
        a,b=plus(u,Y,mask) if z else u
        X=plus(X,(shifted&(a<<1),shifted&(b<<1)),mask)
    assert z==0
    def read(R,j):
        return ((R[0]>>j)&1)-((R[1]>>j)&1)
    return [tuple(read(r,i+j) for r in (X,Y) for j in (0,lane)) for i in range(lane)]

def slope(x,y,i,k,c):
    assert x[:i]==y[:i]
    delta=tuple((a-b)%3 for a,b in zip(x[i],y[i]))
    direction={'H':(1,0,0,-1),'K':(0,-1,1,0),'S':(0,1,1,0)}[k]
    assert delta==tuple(c*v%3 for v in direction),(i,k,c,delta)

def matrix_checks():
    identity=[(1,0,0,1)]+[(0,0,0,0)]*42
    for i in range(1,43):
        for k in 'HKS':slope(matrix(pulse(k,i),42),identity,i,k,1)
    print('direct',42*3)
    count=0
    for anchor,g in schedule(42,True):
        if not anchor:continue
        height=3*(g[-1]-anchor)
        for k in 'HK':
            length,d=shared(k,anchor,height)
            for h in (0,height-1):
                x=matrix(family(k,d,height,h),42)
                for t in g:
                    c=1 if not h else -1
                    y=matrix(family(k,d,height,h+c*(t-anchor)),42)
                    slope(y,x,t,k,-c)
                    count+=1
    print('rotations',count)

def construct(data,table,t,v,u,extra):
    X,Y=t
    m=len(X)-1
    l,z=X[0],Y[0]
    n=total(m)[0]+extra
    e=(int(any(v)),0)
    for j in range(8):
        suffix=expand(l,0,'111'*j+'1'*(-z*l%3))
        a,b,d=action(l,0,e,u,suffix)
        if b==v:break
    assert (a,b)==(z,v) and action(l,0,e,d,suffix)==(z,v,u)
    pad=23+extra-len(suffix)
    tail=expand(l,pad*l%3,'1'*pad)
    pre=next(w for (zz,r,s),w in table.items()
             if zz==pad*l%3 and action(l,zz,r,s,tail)==(0,e,d))
    start=old['from_seed'](l,m,pre+tail)[0]
    want=old['undo'](t,suffix)
    sign={i:-1 if a else 1 for a,g in schedule(m) for i in g}
    assert sorted(sign)==list(range(1,m+1))
    trits={}
    for i in range(1,m+1):
        a=walk(start,expand(l,0,build(m,trits)))
        for h,k in enumerate('HK'):
            trits[k,i]=sign[i]*l*(want[h][i]-a[h][i])%3
    word=pre+tail+expand(l,0,build(m,trits))+suffix
    assert len(word)==n and old['from_seed'](l,m,word)==(t,v)
    jet0,v0=old['from_seed'](l,m,pre[:2])
    assert action(l,jet0[1][0],v0,data[l,pre[:2]],word[2:])==(z,v,u)
    return n

if __name__=='__main__':
    matrix_checks()
    data=seeds()
    tables={l:prefix_table(data,l) for l in (1,2)}
    for row in Path('../mid37/controls.txt').read_text().splitlines():
        if not row.startswith('width'):continue
        a,b,c,d=[tuple(map(int,s)) for s in row.split()[-4:]]
        l=a[0]
        print('hole',l,len(a)-1,*(construct(data,tables[l],(a,b),c,d,e) for e in (0,7)))
    rng=Random(380)
    for l in (1,2):
        a=(l,)+tuple(rng.randrange(3) for _ in range(12))
        b=tuple(rng.randrange(3) for _ in range(13))
        for extra,v,u in [(0,(1,2),(0,1)),(3,(0,0),(1,2)),(5,(2,2),(2,0))]:
            print('width 12',l,v,u,construct(data,tables[l],(a,b),v,u,extra))
