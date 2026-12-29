"""Finite D13 checks. Input is the D11 sorted table."""
import sys
import numpy as np
if not __debug__:
    raise RuntimeError('assertions required')

X=np.load(sys.argv[1]).astype(np.int32)
assert X.shape==(1024,675) and np.all(X[:,135]==2)
Y=np.vstack((X,X))
Y[len(X):,1::2]=2*Y[len(X):,1::2]%3
def size(a):
    return len(np.unique(a,axis=0))

def matrix(file,n):
    F=np.zeros((675,7),dtype=np.int32)
    prev=-1
    for line in open(file):
        j,s=line.split()
        j=int(j)
        assert prev<j<675 and j!=135
        assert len(s)==7 and set(s)<=set('012') and int(s)>0
        F[j]=list(map(int,s))
        prev=j
    assert np.count_nonzero(F.any(axis=1))==n
    return F

F=matrix('seven.txt',65)
K=[395,419,443,479,491,509,527,563,653,671]
assert F[K].any(axis=1).all()
dictionary=set(map(tuple,X[:,K]))
assert not dictionary.intersection(map(tuple,-X[:,K]%3))
sign=np.array([1 if tuple(v) in dictionary else -1 for v in Y[:,K]])
Z=Y.copy()
Z[:,1::2]=Z[:,1::2]*sign[:,None]%3
assert np.array_equal(Z[:1024],Z[1024:])
out=Z@F%3
assert size(out)==1024
print('seven oriented outputs, 65 slots, dictionary size',len(dictionary))
wrong=np.any((Y[1024:]@F%3)!=out[:1024],axis=1)
assert wrong.any()
print('without sign correction, changed codes',wrong.sum(),'distinct outputs',size(Y@F%3))

G=matrix('even.txt',22)
assert not G[1::2].any()
raw=np.column_stack((Y@G%3,(Y[:,659]-Y[:,671])%3))
direct=raw.copy()
direct[:,7]=direct[:,7]**2%3
assert np.array_equal(direct[:1024],direct[1024:])
assert size(direct)==1024
print('eight direct outputs, 24 slots, even codes',size(direct[:,:7]),'raw codes',size(raw))

S=[485,569,632,638,650,653,665,668,671,674]
A=X[:,S]
seen=np.zeros(3**10,dtype=bool)
for v in A:
    seen[(A-v)%3@3**np.arange(10)]=True
assert seen.all()
print('D11 ten slots, realized differences',seen.sum())
