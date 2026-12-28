"""Construct exact-length words using triangular two-pair blocks."""
from functools import lru_cache
from itertools import product
from random import Random
from runpy import run_path
from pathlib import Path
step=run_path('../support/check.py')['step']
pairs=list(product((1,2),repeat=2))
C=((1,2),(2,1))
D=lambda p:((p,p),(3-p,1))

def start(l,m):
    return ((l,)+(0,)*m,(3-l,)+(0,)*m)

def walk(state,word):
    X,Y=state
    n=len(X)
    for a,b in word:
        A,B=step(X,Y,a,b)
        X,Y=A[:n],B[:n]
    return X,Y

def undo(state,word):
    X,Y=state
    l=X[0]
    for a,b in reversed(word):
        z=Y[0]
        A=[l]
        for i in range(1,len(X)):
            A.append((X[i]-a*l*A[-1]-b*z*(Y[i-1]+z*(i==1)))%3)
        B=[(Y[0]+a)%3]+[(Y[i]-a*l*A[i])%3 for i in range(1,len(X))]
        X,Y=tuple(A),tuple(B)
    return X,Y

def blocks(trits):
    out=()
    for i,c in enumerate(trits):
        if i:out+=D(1)
        for j in range(2):
            p=2 if j<c else 1
            out+=D(p)+D(3-p)
    return out

@lru_cache(None)
def low(l,m=3):
    table={start(l,m):()}
    n=0
    while len(table)<3*9**m:
        table={walk(x,(p,)):u+(p,) for x,u in table.items() for p in pairs}
        n+=1
        assert n<50
    return n,table

def solve(a,b):
    n=len(b)
    rows=[[a[j][i] for j in range(n)]+[b[i]] for i in range(n)]
    for i in range(n):
        k=next(k for k in range(i,n) if rows[k][i])
        rows[i],rows[k]=rows[k],rows[i]
        rows[i]=[x*rows[i][i]%3 for x in rows[i]]
        for k in range(n):
            if k!=i and rows[k][i]:
                rows[k]=[(x-rows[k][i]*y)%3 for x,y in zip(rows[k],rows[i])]
    return [row[-1] for row in rows]

def adjust(state,r,desired,first):
    assert state[1][0]==0 and state[1][1]!=0
    def observe(c):
        v=walk(state,blocks(c))
        return walk(v,C)[1][4:] if first else v[0][3:]
    base=observe([0]*r)
    cols=[]
    for i in range(r):
        value=observe([int(j==i) for j in range(r)])
        cols.append([(x-y)%3 for x,y in zip(value,base)])
    trits=solve(cols,[(x-y)%3 for x,y in zip(desired,base)])
    assert observe(trits)==desired
    return blocks(trits)

def realize(target,n):
    X,Y=target
    l,z=X[0],Y[0]
    m=len(X)-1
    assert m>=4 and n>=20*m-38
    suffix=((3-z,1),) if z else ()
    w=undo(target,suffix)
    suffix=C*((1+l*w[1][1])%3)+suffix
    w=undo(target,suffix)
    assert w[1][:2]==(0,3-l)
    a,b=m-3,m-2
    da,db=blocks([0]*a),blocks([0]*b)
    need=undo(w,da+C+db)
    assert need[1][:2]==(0,l)
    k,table=low(l)
    assert k==9
    pad=((1,1),)*(n-len(suffix)-len(da+C+db)-k)
    initial=undo((need[0][:4],need[1][:4]),pad)
    prefix=table[initial]+pad
    u=walk(start(l,m),prefix)
    first=adjust(u,a,undo(w,db)[1][4:],True)
    v=walk(u,first+C)
    last=adjust(v,b,w[0][3:],False)
    out=prefix+first+C+last+suffix
    assert len(out)==n and walk(start(l,m),out)==target
    return out

if __name__=='__main__':
    for l in (1,2):
        print('coverage',l,[low(l,m)[0] for m in range(1,5)])
    rng=Random(3400)
    for m in (4,5,8,12):
        for l,z,h in product((1,2),range(3),range(3)):
            X=(l,)+tuple(rng.randrange(3) for _ in range(m))
            Y=(z,h)+tuple(rng.randrange(3) for _ in range(m-1))
            for extra in (0,1,7):
                realize((X,Y),20*m-38+extra)
        print('targets',m,54)
    for line in Path('../cost32/triangular.txt').read_text().splitlines():
        l,d,mystery=line.split()
        l,d,m=int(l),int(d),len(mystery)
        target=((l,)+(0,)*m,(0,*map(int,mystery)))
        word=realize(target,20*m-38)
        suffix=[((2 if j==0 else 1)*(-1)**j%3,(-1)**j%3) for j in range(d)]
        digits=str(3-l)+''.join(str(c) for pair in word+tuple(suffix) for c in pair)
        print('depth',l,d,m,len(digits),digits)
