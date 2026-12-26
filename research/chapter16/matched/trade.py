"""All ternary pivot-retaining budgets, both adjacent sites."""
from baseline import *
from itertools import product
from functools import lru_cache

@lru_cache(maxsize=40000)
def join(A,B):
    rows=dict(A)
    for j,v in B:
        x=np.frombuffer(v,dtype=np.int8).copy()
        for i,r in rows.items():
            if x[i]:x=(x-x[i]*np.frombuffer(r,dtype=np.int8))%3
        nz=np.flatnonzero(x)
        if not len(nz):continue
        i=int(nz[0])
        x=x*x[i]%3
        for k,r in rows.items():
            if r[i]:rows[k]=((np.frombuffer(r,dtype=np.int8)-r[i]*x)%3).tobytes()
        rows[i]=x.tobytes()
    return tuple(sorted(rows.items()))
def span(X):
    return join((),tuple((0,v.tobytes()) for v in X.astype(np.int8)))
def evaluate(m):
    W=responses(m).astype(np.int16)
    P=[3**(m+1)-3**i-2*(m+1-i) for i in range(1,m+1)]
    D=np.flatnonzero(W.max(1)!=W.min(1)).tolist()
    s=(m+1)//2
    def matrix(d,j,right):
        a=W[d].reshape(3**j,-1)
        return a.T if right else a
    def rank(U,j,right):
        return reduce(np.vstack([np.ones((1,3**(j if right else m-j)),dtype=np.int16)]+[matrix(d,j,right) for d in U]),np.empty((0,3**(j if right else m-j)),dtype=np.int16),3)[0]
    R=[rank(P,j,True) for j in range(m+1)]
    S=[rank(P,j,False) for j in range(m+1)]
    assert all(S[j]>=3**j for j in range(s))
    assert all(R[j]>=3**(m-j) for j in range(s+1,m+1))
    print('m',m,'ranks',R,S,flush=True)
    pool={}
    for site in [s,s+1]:
        if prod(R[:site]+S[site:])>3**(s*(s-1)//2+(m-s)*(m-s+1)//2):continue
        groups={}
        for d in D:
            a=span(matrix(d,site-1,True))
            b=span(matrix(d,site,False))
            groups.setdefault((a,b),set()).add(d)
        def add(U,V):return join(U[0],V[0]),join(U[1],V[1])
        base=tuple(span(np.vstack([np.ones((1,3**(j if r else m-j)),dtype=np.int16)]+[matrix(d,j,r) for d in P])) for j,r in [(site-1,True),(site,False)])
        types={}
        for G,degs in groups.items():types.setdefault(add(base,G),set()).update(degs)
        states={base}
        for G in types:
            if site==s+1 and len(G[0])>=3**(m-s):continue
            states|={add(V,G) for V in states if site==s or len(add(V,G)[0])<3**(m-s)}
            assert len(states)<3000
        print('site, types, states',site,len(types),len(states),flush=True)
        for V in states:
            U=frozenset(d for G,degs in types.items() if add(V,G)==V for d in degs)
            assert set(P)<=U
            cost=prod(R[:site-1])*len(V[0])*len(V[1])
            assert all(R[j]==3**j for j in range(site-1))
            for j in range(site+1,m):
                cost*=rank(U,j,False)
            pool[U]=min(pool.get(U,cost),cost)
    best=(0,0)
    last=[set()]
    for cost in sorted(set(pool.values())):
        trials=[]
        for U,c in pool.items():
            if c!=cost:continue
            T=W[sorted(U)].T
            dist=min(np.count_nonzero(T[i]!=T[:i],axis=1).min() for i in range(1,len(T)))
            trials.append((len(U),int(dist)-1,U))
        now=tuple(max(best[j],max(v[j] for v in trials)) for j in (0,1))
        if now!=best:
            win=[U for k,e,U in trials if (k,e)==now and any(V<=U for V in last)]
            print(cost,*now,'nested winners',len(win),flush=True)
            assert win
            U=sorted(win[0])
            assert min(x[1] for x in profiles(3,m,W,U))==cost
            print("excluded",*sorted(set(D)-set(U)),flush=True)
            last=win
        best=now
if __name__=='__main__':
    for m in range(2,int(sys.argv[1])+1):evaluate(m)
