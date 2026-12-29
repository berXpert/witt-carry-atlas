"""Check fixed linear maps on D11's regenerated normalized coordinates."""
import numpy as np
import sys

if not __debug__:
    raise RuntimeError('assertions required')
X=np.load(sys.argv[1]).astype(np.int32)
assert X.shape==(1024,675) and not X[:,1:135:2].any()
Y=np.vstack((X,X)).copy()
Y[1024:,1::2]=2*Y[1024:,1::2]%3
assert np.all(Y[:1024,135]==2) and np.all(Y[1024:,135]==1)
Y[:,1::2]=2*Y[:,135,None]*Y[:,1::2]%3
assert np.array_equal(Y[:1024],Y[1024:])
for k in (7,8):
    F=np.zeros((675,k),dtype=np.int32)
    prev=-1
    for row in open('forms%d.txt'%k):
        j,s=row.split()
        j=int(j)
        assert prev<j<675 and j!=135
        assert len(s)==k and set(s)<=set('012') and int(s)>0
        F[j]=list(map(int,s))
        prev=j
    codes=Y@F%3
    assert np.array_equal(codes[:1024],codes[1024:])
    assert len(np.unique(codes,axis=0))==1024
    support=np.count_nonzero(F.any(axis=1))
    print(k,'forms,',support,'slots plus orientation,',np.count_nonzero(F),'nonzero entries, 1024 classes')
    print('weights',np.count_nonzero(F,axis=0).tolist())

# Audit the triangular construction independently of its search heuristic.
B=X[[901,639,131,387]]
assert B[:,[0,144]].tolist()==[[2,1],[2,0],[1,0],[1,2]]
matches=(X[:,None,[0,144]]==B[None,:,[0,144]]).all(axis=2)
assert np.all(matches.sum(axis=1)==1)
group=matches.argmax(axis=1)
D=(X-B[group])%3
assert not D[:,:155].any()
p=(D!=0).argmax(axis=1)
levels,counts=np.unique(p[p>0],return_counts=True)
assert levels[0]==155 and levels[-1]==674
assert sorted(counts)==[4]*89+[8]*83
C=np.array([1,-1,-1,1])
assert not (C@B[:,:155]%3).any() and C@B[:,155]%3==1
print('first differences from 4 anchors: 89 groups of 4 and 83 groups of 8')
