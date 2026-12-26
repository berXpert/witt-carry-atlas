"""Compare all closed derivative spaces against the proposed order at eleven bits."""
import sys
from pathlib import Path
import numpy as np
from math import prod
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'distance'))
from frontier import basis,profiles,packed

W=np.fromfile(sys.argv[1],dtype=np.uint8).reshape(2048,4097)
assert W.max()==1
D=W[::2]^W[1::2]
assert np.array_equal(D[:,:2049],np.array([list(x) for x in packed(10)]))
assert not D[:,2049:].any()
P=[4096-2**i-(12-i) for i in range(1,12)]
C={i:sum(int(v)<<k for k,v in enumerate(W[:,i])) for i in P}
R,S,_=profiles(11,C,P)
print('pivot ranks',R,S)
assert all(S[j]>=2**j for j in range(6))
assert all(R[j]>=2**(11-j) for j in range(6,12))
assert S[6:]==[17,9,5,3,2,1] and R[:6]==[1,2,4,8,16,32]
A=set(np.flatnonzero(W.max(0)!=W.min(0)).tolist())
groups={}
for d in sorted(A):
    X=D[:,d].reshape(64,16)
    G=basis(int(x) for x in (X^X[:,:1])@(1<<np.arange(16)))
    groups.setdefault(G,set()).add(d)
spaces={()}
for G in groups:
    spaces |= {basis(V+G) for V in spaces}
print('degrees, degree spaces including zero, reachable spans',len(A),len(groups),len(spaces),flush=True)
T=[int.from_bytes(row,'little') for row in np.packbits(W,axis=1,bitorder='little')]
def distance(U):
    mask=sum(1<<d for d in U)
    return min(((T[i]^T[i+1])&mask).bit_count() for i in range(0,2048,2))
def allpairs(U):
    mask=sum(1<<d for d in U)
    return min(((x^y)&mask).bit_count() for i,x in enumerate(T) for y in T[:i])
def price(V):
    r=[]
    for b in [16,8,4,2,1]:
        rows=[x>>j & ((1<<b)-1) for x in V for j in range(0,16,b)]
        r.append(b+len(basis(rows+[(1<<b)-1])))
    return 2**15*prod(r)
pools=[]
for V in sorted(spaces):
    U=set().union(*(cols for G,cols in groups.items() if basis(V+G)==V))
    assert set(P)<=U
    pools.append((price(V),len(U),distance(U),U))
# Determine when each column enters the monomial sequence.
X=D.copy().reshape(64,16,-1)
for i in range(4):
    z=X.reshape(64,-1,2,2**i,W.shape[1])
    z[:,:,1]^=z[:,:,0]
support=X.any(axis=0).reshape(2,2,2,2,-1).transpose(3,2,1,0,4).reshape(16,-1)
print('h product columns sibling_bound distance next_price_competitors max_size max_sibling count_ties')
for h in range(1,17):
    F=A-set(np.flatnonzero(support[h:].any(axis=0)))
    cost=2**15*prod(b+(h+16//b-1)//(16//b) for b in [16,8,4,2,1])
    assert any(U==F and c==cost for c,_,_,U in pools)
    nextcost=2**15*prod(b+1+h//(16//b) for b in [16,8,4,2,1])
    L=[(k,e) for c,k,e,U in pools if c<nextcost]
    e=allpairs(F)
    print(h,cost,len(F),distance(F),e,len(L),max(k for k,_ in L),max(v for _,v in L),sum(k==len(F) for k,_ in L),flush=True)
