from audit import *
from pathlib import Path
def rank(M,p):
    return reduce(M,np.empty((0,M.shape[1]),dtype=np.int16),p)[0]
for m in (4,6):
    for p in (2,3):
        W=table(p,m)
        r=m//2
        blocks=[slices(W,p,m,[(i+j)%m for j in range(r)]) for i in range(r)]
        winners=[d for d in range(W.shape[1]) if all(rank(A[d],p)==p**r for A in blocks)]
        print('digits, base, count, degrees',m,p,len(winners),*winners,flush=True)
        if winners:
            d=winners[0]
            print('first, counts',d,*np.bincount(W[:,d]))
            print('ranks',[(I,rank(slices(W[:,d:d+1],p,m,list(I))[0],p)) for I in combinations(range(m),r) if 0 in I],flush=True)
