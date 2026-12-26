import numpy as np
from itertools import combinations
from collections import Counter
X=np.memmap('rows',dtype='u1',mode='r',shape=(531441,1151))
i,j,d=np.loadtxt('cross',dtype=int).T
p,q=np.loadtxt('atlas12',dtype=int,usecols=(2,3)).T
assert len(p)==531441 and sum(p!=q)==157030
assert Counter(map(int,d))=={1:16,2:21,3:41}
assert len(set(zip(i,j)))==78
assert np.all((p[i]!=q[i])!=(p[j]!=q[j]))
assert set(abs(p[np.r_[i,j]]-q[np.r_[i,j]]))=={0,162}
D=(X[i,:989].astype(int)-X[j,:989])%3
assert np.all((D!=0).sum(1)==d)
S=np.array([972,984,988,990])
assert Counter((np.nonzero(D[d==1])[1]+2).tolist())=={972:8,984:2,988:2,990:4}
for a,b in combinations([972,984,990],2):
 assert set((v[a-2]*v[b-2])%3 for v in D[d==2])>={1,2}
H=np.array([[1,1,1,1],[0,1,0,1],[1,0,1,1],[1,1,1,0]])
M=D[:,S-2]@H.T%3!=0
T=[1013,1016,1023,1033]
B=X[i,989:-1]!=X[j,989:-1]
assert B[d==1].sum(0).max()==15
for r,k in [(1,1),(2,3),(3,4)]:
 assert min(d+M[:,:k].sum(1))>=r+1
 for t in combinations(T,r+1):
  assert min(d+B[:,np.array(t)-991].sum(1))>=r+1
 assert 991+np.argmax(np.all(d[:,None]+B.cumsum(1)>r,axis=0))==[0,1004,1005,1007][r]
u,v=[int(w,3) for w in ('211112211221','211112212221')]
assert np.array_equal(X[u],X[v]) and p[u]==q[u]==p[v]==q[v]==1458
with open('witnesses.tsv','w') as f:
 print('first','second','orders1','orders2','degree:delta',sep='\t',file=f)
 for a,b,row in sorted(zip(i,j,D),key=lambda z:(np.count_nonzero(z[2]),z[0])):
  print(np.base_repr(a,3).zfill(12),np.base_repr(b,3).zfill(12),f'{p[a]},{q[a]}',f'{p[b]},{q[b]}',','.join(f'{k+2}:{row[k]}' for k in np.flatnonzero(row)),sep='\t',file=f)
u,v=[int(w,3) for w in ('111101111212','111101121212')]
assert np.array_equal(X[u,:1003],X[v,:1003]) and p[u]==p[v]==1458 and q[u]==q[v]==1296
