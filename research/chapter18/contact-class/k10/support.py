"""Every successful rank-one change of K9 preserves its kernel."""
import numpy as np
import sys
sys.path[:0]=['k9','k8','k7','k5']
import four


def check(D):
    M=np.array(four.columns)[:,None]//3**np.arange(4)%3
    y=D@M%3
    assert y.any(1).all()
    for i in range(1,81):
        v=i//3**np.arange(4)%3
        if v[np.flatnonzero(v)[0]]==2:
            continue
        a=np.vstack((D[(y==v).all(1)],-D[(y==2*v%3).all(1)]))%3
        # Count restrictions of l to the span of the oriented rows.
        w=a.copy()
        k=0
        for r in range(len(a)):
            nz=np.flatnonzero(w[r,k:])
            if not len(nz):
                continue
            j=k+nz[0]
            w[:,[j,k]]=w[:,[k,j]]
            w[:,k]=w[:,k]*w[r,k]%3
            u=w[r].copy()
            u[k]=0
            w=(w-w[:,k,None]*u)%3
            k+=1
        w=w[:,:k].astype(np.int16)
        X=np.empty((1,0),np.int16)
        for j in range(k+1):
            rows=(w[:,j:]!=0).sum(1)==0
            if j:
                rows&=w[:,j-1]!=0
                X=np.column_stack((np.repeat(X,3,axis=0),np.tile(np.arange(3,dtype=np.int16),len(X))))
            for t in np.flatnonzero(rows):
                X=X[(X@w[t,:j])%3!=1]
        assert k==20 and len(X)==2
    print('40 lines, rank 20 and two admissible restrictions each')
