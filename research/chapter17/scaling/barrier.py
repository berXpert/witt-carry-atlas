"""Quadratic lower bound on the changing coordinates, including arbitrary intermediate degrees."""
from util import *
def slopes(Z):
    # Nonzero linear forms on (1,x+y), normalized up to sign.
    N=Z.shape[1]
    ok=[]
    for start in range(1,3**N,50000):
        L=(np.arange(start,min(start+50000,3**N))[:,None]//(3**np.arange(N))%3).astype('int16')
        L=L[L[np.arange(len(L)),(L!=0).argmax(1)]==1]
        for j in range(0,len(Z),8):
            L=L[(L@Z[j:j+8].T%3!=0).all(1)]
            if not len(L):break
        ok.extend(L)
    return np.array(ok)
def test(n):
    A,x,y,w=read(n)
    i,j=A.index({16:8748,20:78732}[n]),len(A)-1
    Z=np.column_stack([np.ones(len(x),int),(x+y)%3]).astype('int16')
    def eligible(k):
        return slopes(np.unique(Z[(w==1)&(x[:,k]!=y[:,k])],axis=0))
    U,V=eligible(i),eligible(j)
    assert len(U)=={16:17,20:2}[n] and len(V)==1
    ix=np.flatnonzero((w==2)&(x[:,i]!=y[:,i])&(x[:,j]!=y[:,j]))
    M=[]
    for u in U:
        for v in (V[0],-V[0]):
            if (u[1+j]-v[1+i])%3:continue
            delta=(x[:,i]-y[:,i])*(Z@u)+(x[:,j]-y[:,j])*(Z@v)
            M.append(delta[ix]%3==0)
    miss=np.unique(np.array(M),axis=0)
    print(n,len(U),len(V),len(ix),len(miss),miss.sum(1))
    minimal=[u for u in miss if not any(np.all(z<=u) and np.any(u!=z) for z in miss)]
    print('minimal',len(minimal))
    # If two checks miss the same distance-two pair, the triple fails.
    pairs=[(i,j) for i,a in enumerate(miss) for j,b in enumerate(miss) if i<=j and not (a&b).any()]
    print('disjoint',pairs)
    for a,b in pairs:
        assert np.all(((miss[a]|miss[b])&miss).any(1))
    return ix,miss
if __name__=='__main__':
    for n in (16,20):test(n)
