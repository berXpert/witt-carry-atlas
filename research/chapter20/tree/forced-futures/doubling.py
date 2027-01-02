"""Independent finite-field check on the quotient by the image of A."""
import numpy as np
from pathlib import Path
A=np.loadtxt(Path(__file__).resolve().parents[2]/'data/81.csv',dtype=np.int64,delimiter=',')
n=len(A)
assert n==81 and np.array_equal(A,A[1][np.outer(np.arange(n),np.arange(n))%n])
def rank(M):
    B=M.copy()%3
    r=0
    for c in range(B.shape[1]):
        hits=np.flatnonzero(B[r:,c])
        if not len(hits):continue
        k=r+hits[0]
        B[[r,k]]=B[[k,r]]
        B[r]=(B[r]*B[r,c])%3
        B[r+1:]=(B[r+1:]-B[r+1:,c,None]*B[r])%3
        r+=1
    return r
I=np.eye(n,dtype=np.int64)
P=I[(2*np.arange(n))%n]
assert rank(A)==57 and rank(np.c_[A,P@A])==57
for a,expected in [(1,[1,1,2,7]),(-1,[2,3,8])]:
    R=I
    d=[0]
    for j in range(1,10):
        R=R@(P-a*I)%3
        d.append(n-rank(np.c_[A,R]))
    sizes=[j for j in range(1,9)for _ in range(2*d[j]-d[j-1]-d[j+1])]
    print(a,d,sizes)
    assert sizes==expected
assert [24-d[i] for i in range(0,9,2)]==[24,18,15,13,11]
