"""Base-five short-interval ranks with full binary and ternary controls."""
from math import comb
import numpy as np


def power(f,p,mod,limit):
    size=1+(len(f)**(p-1)*max(f)**p).bit_length()//8
    x=int.from_bytes(b''.join(v.to_bytes(size,'little') for v in f),'little')
    h=x**p & ((1<<(8*size*limit))-1)
    data=h.to_bytes(size*min(limit,p*(len(f)-1)+1),'little')
    return [int.from_bytes(data[i:i+size],'little')%mod for i in range(0,len(data),size)]


def table(p,n,limit):
    def visit(old):
        j=len(old)
        old=[power(x,p,p**(j-i+1),limit) for i,x in enumerate(old)]
        f=[0]*min(limit,p**j)
        for i,x in enumerate(old):
            for k in range(1,min(len(f),len(x))):
                f[k]-=p**i*x[k]
        assert all(v%p**j==0 for v in f)
        f=[(v//p**j)%p for v in f]
        if j==n+1:
            yield f
        else:
            for b in range(p):
                f[0]=b
                yield from visit(old+[f])
    return np.array(list(visit([[1,1]])),dtype=np.int32)


def rank(W,p):
    A=W.copy()
    first=0
    r=0
    det=1
    for j in range(A.shape[1]):
        nz=np.flatnonzero(A[r:,j])
        if not len(nz):continue
        i=r+nz[0]
        if i!=r:
            A[[i,r]]=A[[r,i]]
            det=-det
        t=int(A[r,j])
        det=det*t%p
        u=A[r,j:]*pow(t,-1,p)%p
        multiplier=A[r+1:,j]
        A[r+1:,j:]=(A[r+1:,j:]-np.outer(multiplier,u))%p
        r+=1
        if j+1<=A.shape[0]:first=r
        if r==A.shape[0]:return first,det if j+1==r else 0,j+1
    raise AssertionError("increase degree cutoff")


def run(p,n):
    N=p**n
    W=table(p,n,min(p**(n+1),N+p+15))
    tx=W.sum(axis=0)%p
    assert all(tx[k]==(0 if k==0 or k>=p else (-comb(p,k)//p)%p)
               for k in range(len(tx)))
    out=[]
    for j in range(1,p):
        out.append(rank(W[:,j:],p))
    if (p,n)==(5,4):
        assert out==[(625,1,625),(624,0,627),(624,0,626),(624,0,627)]
    print(p,n,N,*out,flush=True)


if __name__=='__main__':
    for p,n in [(2,8),(3,6),(5,4),(7,3),(11,2)]:
        for m in range(1,n+1):
            run(p,m)
