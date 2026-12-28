"""Geometric clocks, four-trit controls, and independent seed checks."""
import sys
from pathlib import Path
from random import Random
sys.path[:0]=['../mid39','../mid38']
from check import matrix
from construct import recipe,seeds,prefix_table,expand,action,old,walk,primitives

loops={}
for line in Path('loops.txt').read_text().splitlines():
    a,b,c,t,n,w=line.split()
    assert len(w)==int(n)
    loops[int(a),int(b),int(c),int(t)]=w
U=loops[1,1,2,1]
clocks=(primitives['S',1],primitives['H',1],loops[0,2,0,1],loops[1,2,1,1])

def test_loops():
    assert len(loops)==16
    for (a,b,c,t),w in loops.items():
        for l in (1,2):
            assert action(l,0,(1,0),(1,2),expand(l,0,w))==(0,(1,0),(1,2))
        assert (a*a+b*c)%3==0
        for r in range(5):
            i=(3**(r+1)-1)//2
            M=matrix(w*3**r,i)
            assert M[:i]==[(1,0,0,1)]+[(0,0,0,0)]*(i-1)
            assert tuple(x%3 for x in M[i])==tuple(x*t**r%3 for x in (a,b,c,-a))
    print('loops',len(loops),'leading matrices',len(loops)*5)

def choose(m):
    powers=[3**j for j in range(1,1+len(bin(m)))]
    t=next(p for p in powers if p>m)
    if t==m+1:
        return (t-1)//2,t,t//3,U*(t//3)
    i,t,c=min((i,t,c) for t in powers for i,c in
              ((t,1),((3*t-1)//2,0),(2*t,2)) if 2*i>=m)
    assert 4*i<=3*m
    height=1
    while height*3<=i:height*=3
    height*=3
    tick=1
    while 18*tick<=m:tick*=3
    core=U*t if c==0 else recipe('H',i,1)+recipe('K',i,2)
    return i,height,tick,core

def build(N,core,h):
    return ''.join(V*(N-j)+core+V*j for V,j in zip(clocks,h))

def construct(data,table,l,m,v,u,extra):
    i,N,tick,core=choose(m)
    powers=[]
    x=1
    while x<=tick:
        powers.append(x)
        x*=3
    jobs=sorted([(i+x,x,0) for x in powers]+
                [(i+(3*x-1)//2,x,2) for x in powers[1:]])
    assert len({s for s,j,k in jobs})==2*len(powers)-1
    assert all(m<2*s<=2*m for s,j,k in jobs)
    rng=Random(400*m+l)
    e=(int(any(v)),0)
    for j in range(8):
        suffix=expand(l,0,'111'*j+'11')
        z,b,d=action(l,0,e,u,suffix)
        if b==v:break
    assert (z,b,d)==(l,v,u)
    pad=23+extra-len(suffix)
    tail=expand(l,pad*l%3,'1'*pad)
    pre=next(w for (zz,b,d),w in table.items()
             if zz==pad*l%3 and action(l,zz,b,d,tail)==(0,e,u))
    start=old['from_seed'](l,m,pre+tail)[0]
    h=[0]*4
    target={s:(rng.randrange(3),rng.randrange(3)) for s,j,k in jobs}
    def current():
        M=matrix(build(N,core,h),m)
        A,B=start
        X,Y=list(A),list(B)
        for i,(a,b,c,d) in enumerate(M[1:],1):
            if a or b or c or d:
                for j in range(m+1-i):
                    X[i+j]=(X[i+j]+a*A[j]+b*B[j])%3
                    Y[i+j]=(Y[i+j]+c*A[j]+d*B[j])%3
        return walk((tuple(X),tuple(Y)),suffix)
    for s,j,k in jobs:
        X,Y=current()
        a=(target[s][0]-X[s])*l%3
        b=((target[s][1]-Y[s])*l-2*a)%3
        h[k]+=a*j
        h[k+1]+=(b if k else (-a-b)%3)*j
    raw=build(N,core,h)
    word=pre+tail+expand(l,0,raw)+suffix
    X,Y=current()
    assert len(word)==41+4*len(core)+67*N+extra
    if N==m+1:assert len(word)==41+249*tick+extra
    assert all((X[i],Y[i])==t for i,t in target.items())
    jet,v0=old['from_seed'](l,m,pre[:2])
    assert action(l,jet[1][0],v0,data[l,pre[:2]],word[2:])==(l,v,u)
    if m<=80:
        assert old['from_seed'](l,m,word)==((X,Y),v)
    print('width',m,'sign',l,'trits',len(target)*2,'pairs',len(word),'h',*h)

if __name__=='__main__':
    test_loops()
    data=seeds()
    for l in (1,2):
        table=prefix_table(data,l)
        for m in (12,26,30,42,80,242,243):
            construct(data,table,l,m,(1,2) if l==1 else (0,0),(1,2) if l==1 else (2,0),0 if l==1 else 5)
