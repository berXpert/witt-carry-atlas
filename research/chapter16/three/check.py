"""Exact three-site checks. Input is a prefix such as /tmp/table14-."""
from pathlib import Path
import sys
from itertools import product
from math import prod,log2
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'layout'))
from layout import table,rank,np

def profile(t,blocks,sites):
    n=t.shape[1]
    z=np.ones((len(t),),dtype=np.uint8)
    for block in blocks:
        x=np.column_stack([np.ones(len(t),dtype=np.uint8),t[:,block]])
        z=z[...,None]*x.reshape(len(t),*([1]*(z.ndim-1)),-1)%3
    r=[]
    for j in range(n+1):
        a=sum(s<=j for s in sites)
        u=z.reshape(3**j,3**(n-j),*z.shape[1:])
        v=u.transpose(0,*range(2,a+2),1,*range(a+2,u.ndim))
        r.append(rank(v.reshape(prod(v.shape[:a+1]),-1)))
    return r

t=table(sys.argv[1]+'7')
F,G=[t[:,i].reshape(27,81) for i in (-1,-2)]
assert rank(F)==26 and rank(np.vstack([F,np.ones_like(F)]))==27
assert rank(np.hstack([F,G]))==27 and rank(G)>1
for n in (7,10):
    v=table(sys.argv[1]+str(n))
    b=(n+1)//2
    r=profile(v,[[0],list(range(1,b-1)),list(range(b-1,n))],[1,b-1,b])
    assert r==[min(3**j,1+3**(n-1-j)) for j in range(n)]+[1]
    print(n,r,prod(r),round(log2(prod(r)),6))
cases=[]
for labels in product('ABC',repeat=7):
    if len(set(labels))<3:continue
    blocks=[[i for i,l in enumerate(labels) if l==s] for s in 'ABC']
    cases.append((profile(t,blocks,[0,4,8]),''.join(labels)))
assert len(cases)==1806
for j in (None,3,4):
    scores=[(prod(r)*(1 if j is None else r[j]**4),s,r) for r,s in cases]
    best=min(scores)
    print(j,best,sum(x[0]==best[0] for x in scores))
