"""Shortest ordinary contiguous interval distinguishing all linear combinations."""
from baseline import *
def dense_rank(W,p):
    return reduce(W,np.empty((0,W.shape[1]),dtype=np.int16),p)[0]
def audit(p,m):
    W=np.array([list(r[:-1]) for r in packed(m)],dtype=np.int16).T if p==2 else responses(m).astype(np.int16)
    n=p**m
    B={}
    windows=[]
    for end,w in enumerate(W):
        v=w.copy()
        left=end
        while v.any():
            j=int(np.argmax(v!=0))
            v=v*v[j]%p
            if j not in B:
                B[j]=(left,v)
                break
            if B[j][0]<left:B[j],(left,v)=(left,v),B[j]
            v=(v-B[j][1])%p
        if len(B)==n:
            start=min(x[0] for x in B.values())
            windows.append((end-start+1,start,end))
    width,a,b=min(windows)
    assert dense_rank(W[a:b+1],p)==n
    if m<=4:
        assert all(dense_rank(W[j:j+width-1],p)<n for j in range(len(W)-width+2))
    print(p,m,n,width,a,b,sum(x[0]==width for x in windows),flush=True)
for m in range(1,6):
    for p in (2,3):audit(p,m)
