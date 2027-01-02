"""Independent signed-convolution check on the archived modular product kernel."""
from math import gcd, lcm
from pathlib import Path
import numpy as np

def cycles(n):
    todo=set(range(n))
    while todo:
        x=min(todo)
        cycle=[]
        while x in todo:
            todo.remove(x)
            cycle.append(x)
            x=2*x%n
        yield cycle

def fold(w,d):
    return w.reshape(-1,d).sum(axis=0)

def multiply(A,B,s,t):
    C=np.zeros_like(A)
    blocks=list(cycles(len(A)))
    skipped=0
    cost=0
    for i in blocks:
        for j in blocks:
            for k in blocks:
                m,n=gcd(len(i),len(j)),gcd(len(j),len(k))
                d=gcd(m,n)
                factor=len(j)//lcm(m,n)
                if factor%3==0:
                    skipped+=1
                    continue
                h=fold(A[i[:m],j[0]],d)
                g=fold(B[j[:n],k[0]],d)
                z=np.arange(d)
                wave=factor*(h[(z[:,None]+s*z)%d]@g)
                cost+=d*d
                C[np.ix_(i,k)]+=wave[(np.arange(len(i))[:,None]-s*t*np.arange(len(k)))%d]
    assert np.array_equal(C%3,(A@B)%3)
    print(len(A),s,t,skipped,cost)
    return C%3

A=np.loadtxt(Path(__file__).resolve().parents[2]/'data/81.csv',delimiter=',',dtype=np.int64)
rng=np.random.default_rng(35)
for m in range(1,6):
    n=3**m
    ij=np.outer(np.arange(n),np.arange(n))%n
    X=A if m==4 else rng.integers(0,3,n)[ij]
    Y=rng.integers(0,3,n)[ij]
    Z=multiply(X,Y,1,1)
    assert np.array_equal(multiply(Z,X,-1,1),multiply(X,multiply(Y,X,1,1),1,-1))
