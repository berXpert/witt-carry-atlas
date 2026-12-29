"""Tangent changes forced by E and Q at the next stable degree."""
import sys
from functools import lru_cache
from itertools import combinations

base=131220
def stride(j):
    b=1
    while not j%3:
        b*=3
        j//=3
    return b


@lru_cache(200000)
def moves(d,i,n):
    b=stride(d)
    out=[]
    for l in range(b,1+(n-1)//i,b):
        k=l
        m=d
        c=1
        while k and c:
            if k%3>m%3:c=0
            elif k%3==1:c*=m%3
            k//=3
            m//=3
        if c:out.append((i*l,c%3,l%2))
    return out


def step(X,d,i,a,proj):
    if not a:return X
    out=X.copy()
    for j,v in X.items():
        for delta,c,p in moves(d+j,i,lenlimit[d]-j):
            if proj and (d+j+delta)%3==0:continue
            k=j+delta
            r=(out.get(k,0)+c*v*a**p)%3
            if r:out[k]=r
            else:out.pop(k,None)
    return out


def compare(w,z,N):
    global lenlimit
    k,X,Y=w
    l,G,S=z
    if k!=l or X[0]!=G[0]:return 0,()
    d=52488+k
    lenlimit={base:N,d:100}
    X={j:v for j,v in X.items() if j<100}
    Y={j:v for j,v in Y.items() if j<N}
    pivots=[(j,stride(base+j)) for j in Y if j<N]
    stack=[(1,X,Y,())]
    best=-1
    while stack:
        i,H,Q,path=stack.pop()
        m=min(N,min(j+b*i for j,b in pivots))
        mismatch=min((j for j in Q.keys()|S.keys() if j<m and Q.get(j)!=S.get(j)),default=m)
        if mismatch<m:
            if mismatch>best:best=mismatch;witness=path
            continue
        if m==N:return N,path
        assert i<100
        options=range(3) if (d+i)%3==0 else [(G.get(i,0)-H.get(i,0))*d*H[0]%3]
        for a in options:
            stack.append((i+1,step(H,d,i,a,True),step(Q,base,i,a,False),path+(a,)))
    return best,witness


def inputs(path):
    for line in open(path):
        w,k,e,q=line.split()
        k=int(k)
        yield w,(k,{i:v for i,v in enumerate(bytes.fromhex(e)) if v and (i+k)%3},
                 {i:v for i,v in enumerate(bytes.fromhex(q)) if v})


if __name__=='__main__':
    tests=list(inputs(sys.argv[1]))
    for (w,a),(z,b) in combinations(tests,2):
        if w[-13]!=z[-13] or w[-7]==z[-7] or a[0]!=b[0]:continue
        r,p=compare(a,b,11500)
        assert r<11500
        ok,_=compare(a,b,r)
        assert ok==r
        raw=min(j for j in a[2].keys()|b[2].keys() if a[2].get(j)!=b[2].get(j))
        print(w,z,a[0],raw,r,a[0]+r+1,''.join(map(str,p)),flush=True)
