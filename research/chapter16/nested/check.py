"""Test pivot exchanges and central rank hypotheses for the binary flag."""
import ctypes
from pathlib import Path
import subprocess
import sys
import numpy as np


def pivots(rows):
    basis={}
    for x in rows:
        while x:
            j=x.bit_length()-1
            if j not in basis:
                basis[j]=x
                break
            x^=basis[j]
    return sum(1<<j for j in basis)


def pack(a):
    return [int.from_bytes(r,'little') for r in np.packbits(a,axis=1,bitorder='little')]


def cuts(T,m,s):
    degrees=[2**(m+1)-2**i-(m+1-i) for i in range(1,m+1)]
    A=np.column_stack([np.ones(len(T),np.uint8),T[:,degrees]])
    for j in (s-1,s):
        G=A.reshape(2**j,2**(m-j),-1)
        R=pivots(pack(G.reshape(2**j,-1))).bit_count()
        S=pivots(pack(G.swapaxes(1,2).reshape(-1,2**(m-j)))).bit_count()
        if j==s-1:
            assert R==2**j and S>=R
        else:
            assert R>=2**(m-j) and S==1+2**(m-j-1)


def margin(T,gain,loss=()):
    a,b=[(len(u)+63)//64 for u in (gain,loss)]
    X=np.zeros((len(T),8*(a+b)),np.uint8)
    for mask,pos in [(gain,0),(loss,8*a)]:
        if not len(mask):continue
        y=np.packbits(T[:,mask],axis=1)
        X[:,pos:pos+y.shape[1]]=y
    return gap(ctypes.c_void_p(X.ctypes.data),len(T),a,b)


def check(m):
    if len(sys.argv)==5:
        data=Path(sys.argv[4]+str(m)).read_bytes()
    else:
        data=subprocess.check_output([sys.argv[1],str(m),''])
    T=np.frombuffer(data.replace(b'\n',b''),np.uint8).reshape(2**m,2**(m+1))-48
    assert T.max()<=1
    del data
    s=(m+1)//2
    t=m-1-s
    n=2**t
    cuts(T,m,s)
    # Mobius transform on suffix coordinates only. Reverse the bit order
    # so the first suffix bit is the least significant monomial bit.
    D=T[::2]^T[1::2]
    for i in range(t):
        W=D.reshape(-1,2,2**i,D.shape[1])
        W[:,1]^=W[:,0]
    D=D.reshape(2**s,*([2]*t),-1).transpose(t+1,0,*reversed(range(1,t+1))).reshape(-1,2**s,n)
    A=[pivots(int.from_bytes(row,'little') for row in rows)|1
       for rows in np.packbits(D,axis=-1,bitorder='little')]
    F=[[d for d,v in enumerate(A) if v.bit_length()==i+1] for i in range(n)]
    count=[]
    lower=[]
    exact=[]
    for i in range(1,n-1):
        gain=F[i]
        delta=margin(T,gain)
        for j in range(i+1,n):
            loss=[d for d in F[j] if not (A[d]>>i&1)]
            count.append(len(gain)-len(loss))
            h=delta-len(loss)
            if h<=0:
                h=margin(T,gain,loss)
                exact.append((i,j,h))
            lower.append(h)
    assert all(x>0 for x in count) and all(x>=0 for x in lower)
    print(m,n,len(count),min(count,default='-'),min(lower,default='-'),exact,flush=True)


if __name__=='__main__':
    gap=ctypes.CDLL(sys.argv[2]).margin
    for m in range(4,int(sys.argv[3])+1):
        check(m)
