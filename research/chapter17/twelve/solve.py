import numpy as np,itertools
from collections import Counter
X=np.memmap('rows',dtype='u1',mode='r',shape=(531441,1151))
i,j,d=np.loadtxt('cross',dtype=int).T
p,q=np.loadtxt('atlas12',dtype=int,usecols=(2,3)).T
assert np.all((p[i]!=q[i])!=(p[j]!=q[j]))
B=X[i,989:-1]!=X[j,989:-1]
print(Counter(np.flatnonzero(X[u,:989]!=X[v,:989]).item()+2 for u,v in zip(i[d==1],j[d==1])))
print('best single',max(B[d==1].sum(0)),991+np.argmax(B[d==1].sum(0)))
for r in range(1,4):
 for k in range(r,r+5):
    C=B[d<=r];need=(r+1-d[d<=r])
    # Last degree must hit every remaining deficit and exceed previous degrees.
    solutions=[]
    for s in itertools.combinations(range(161),k-1):
        rem=need-C[:,s].sum(1)
        if rem.max()>1:continue
        a=s[-1]+1 if s else 0
        for z in np.flatnonzero(C[rem>0,a:].all(0))+a:
            solutions.append(tuple(int(x)+991 for x in (*s,z)))
    print(r,k,len(solutions),min(solutions,key=lambda t:(max(t),t),default=None),flush=True)
    if solutions:
        best=min(solutions,key=lambda t:(max(t),t))
        assert min(d+B[:,np.array(best)-991].sum(1))>=r+1
        u,v=[int(w,3) for w in ('211112211221','211112212221')]
        print('example diff',np.flatnonzero(X[u]!=X[v])[:10]+2)
        break
