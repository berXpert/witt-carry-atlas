"""Integer-checked LP bounds, branching on binary choices when necessary."""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from itertools import combinations
import sys
A=[44,*range(47,121)]
P={120,119,116,109,94,63}
M=np.array([list(map(int,r)) for r in (Path(__file__).resolve().parents[2]/'chapter15/sixbit/matrix.txt').read_text().splitlines()])
a,b=np.triu_indices(32,1)
T=M[:,64:121]
Z=T[2*a]^T[2*b]
F={44,47,51,60,61,63}
assert {i for i in A if M[0,i]!=M[1,i]}==F
B=sorted(set(A)-F-set(range(64,121)))
def exclude(z,d,k,counts):
    # Only branches with demand still outstanding can reach this point.
    counts[0]+=1
    if d.max()>k or (z.sum(1)<d).any():return
    active=d>0
    z=z[active]
    d=d[active]
    r=linprog(np.ones(z.shape[1]),-z,-d,bounds=(0,1),method='highs')
    assert r.success
    w=np.rint(-r.ineqlin.marginals*10**6).astype(np.int64)
    assert w.min()>=0 and w.max()<=10**8
    scores=w@z
    if w@d>sum(sorted(scores.tolist(),reverse=True)[:k]):
        counts[1]+=1
        return
    i=np.argmin(abs(r.x-.5))
    assert 0<r.x[i]<1
    rest=np.delete(z,i,axis=1)
    exclude(rest,d-z[:,i],k-1,counts)
    exclude(rest,d,k,counts)

def run(keep,n):
    fixed=F|(P if keep else set())
    high=[i-64 for i in fixed if i>=64]
    z=np.delete(Z,high,axis=1)
    count=[0,0,0]
    for optional in combinations(B,n):
        W=M[:,sorted(fixed|set(optional))]
        if (W[::2]^W[1::2]).sum(1).min()<6:continue
        d=6-np.minimum.reduce([(W[2*a+i]^W[2*b+j]).sum(1) for i in range(2) for j in range(2)])
        count[2]+=1
        exclude(z,d,20+keep-len(fixed)-n,count)
    print(keep,n,*count,flush=True)
    return count[2]
if __name__=='__main__':
    if not __debug__:raise SystemExit("Enable assertions")
    for keep in (1,0):
        total=0
        for n in range(13):total+=run(keep,n)
        assert total==1408
