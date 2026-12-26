"""Minimum-size recovery with free choice of ordinary degrees, augmented output."""
from baseline import *
from functools import lru_cache
from collections import Counter
from itertools import combinations
def audit(p,m):
    W=np.array([list(r[:-1]) for r in packed(m)],dtype=np.int16).T if p==2 else responses(m).astype(np.int16)
    P=tuple(sorted(p**(m+1)-p**i-(p-1)*(m+1-i) for i in range(1,m+1)))
    def visit(S,code,left):
        if len(S)==m:
            yield S
            return
        ok=[]
        for d in left:
            y=p*code+W[d]
            if np.all(np.bincount(y,minlength=p**(len(S)+1))==p**(m-len(S)-1)):ok.append(d)
        for i,d in enumerate(ok):
            if len(ok)-i<m-len(S):break
            yield from visit(S+(d,),p*code+W[d],ok[i+1:])
    valid=list(visit((),np.zeros(W.shape[1],dtype=int),range(len(W))))
    assert P in valid
    products=np.ones((len(valid),m+2),dtype=np.int64)
    for j in range(m+1):
        for right in [True,False]:
            def vectors(d):
                X=W[d].reshape(p**j,-1)
                return X.T if right else X
            width=p**(j if right else m-j)
            # Eliminate column vectors into a small echelon basis.
            def append(B,X):
                B=dict(B)
                for row in X:
                    v=row.copy()
                    while v.any():
                        i=int(np.argmax(v!=0))
                        if i not in B:
                            B[i]=(v*v[i]%p).tobytes()
                            break
                        v=(v-v[i]*np.frombuffer(B[i],dtype=np.int16))%p
                    if len(B)==width:break
                return tuple(B.items())
            base=append((),[np.ones(width,dtype=np.int16)])
            V={d:append((),vectors(d)) for d in set().union(*map(set,valid))}
            @lru_cache(None)
            def add(B,d):
                if len(B)==width:return B
                return append(B,[np.frombuffer(x,dtype=np.int16) for _,x in V[d]])
            def rk(S):
                B=base
                for d in S:B=add(B,d)
                return len(B)
            ranks=np.array([rk(S) for S in valid])
            if right:products[:,j+1:]*=ranks[:,None]
            else:products[:,:j+1]*=ranks[:,None]
            add.cache_clear()
    best=products.min(1)
    for i in (valid.index(P),int(best.argmin())):
        assert list(products[i])==[x[1] for x in profiles(p,m,W,list(valid[i]))]
    i=int(best.argmin())
    print(p,m,len(valid),best[valid.index(P)],best[i],(best==best[i]).sum(),valid[i],np.flatnonzero(products[i]==best[i]).tolist(),flush=True)
for m in range(2,6):
    for p in (2,3):audit(p,m)
