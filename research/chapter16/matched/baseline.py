"""Compare binary and ternary coefficient additions with identical wire conventions."""
from pathlib import Path
import sys
from math import prod
import numpy as np
root=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(root/'capacity'),str(root/'alternative')]
from check import packed
from atlas_wire import responses

def reduce(B,X,p):
    B=B.copy()
    X=X.copy()
    r=0
    for j in range(B.shape[1]):
        k=np.flatnonzero(B[r:,j])
        if not len(k):continue
        i=r+k[0]
        B[[r,i]]=B[[i,r]]
        B[r]=B[r]*B[r,j]%p
        B[r+1:]=(B[r+1:]-B[r+1:,j,None]*B[r])%p
        X=(X-X[:,j,None]*B[r])%p
        r+=1
    return r,X

def profiles(p,m,W,P):
    X=np.vstack([np.ones(W.shape[1],dtype=np.int16),W[P]])
    ranks=[];fits=[]
    for right in [True,False]:
        row=[];good=[]
        for j in range(m+1):
            def flatten(T):
                U=T.reshape(len(T),p**j,-1)
                if right:U=U.transpose(0,2,1)
                return U.reshape(-1,U.shape[-1])
            r,Y=reduce(flatten(X),flatten(W),p)
            row.append(r)
            good.append(~Y.reshape(len(W),-1).any(axis=1))
        ranks.append(row);fits.append(good)
    R,S=ranks
    for s in range(m+2):
        U=np.flatnonzero(np.logical_and.reduce(fits[0][:s]+fits[1][s:]) & (W.max(1)!=W.min(1)))
        assert set(P)<=set(U)
        yield s,prod(R[:s]+S[s:]),U

def run(p,m):
    W=np.array([list(r[:-1]) for r in packed(m)],dtype=np.int16).T if p==2 else responses(m).astype(np.int16)
    P=[p**(m+1)-p**i-(p-1)*(m+1-i) for i in range(1,m+1)]
    out=list(profiles(p,m,W,P))
    for s,c,U in out:
        if c!=min(x[1] for x in out) and s!=m+1:continue
        T=W[U].T
        d=min(np.count_nonzero(T[i]!=T[:i],axis=1).min() for i in range(1,len(T)))
        print(p,m,s,c,len(U),d-1,'of',sum(W.max(1)!=W.min(1)),flush=True)
if __name__=='__main__':
    for m in range(2,6):
        for p in [2,3]:run(p,m)
