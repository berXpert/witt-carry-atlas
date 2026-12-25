"""Exact line costs for fixed ternary digit positions and two output sites."""
from pathlib import Path
from math import prod, log2
import sys
import numpy as np


def table(path):
    data = Path(path).read_bytes().splitlines()
    n = len(data[0])
    t = np.frombuffer(b''.join(data),dtype=np.uint8).reshape(3**n,n)-48
    assert t.max()<3 and len(set(data))==3**n
    return t


def rank(m):
    # Sparse pivot search on disjoint bit planes for residues one and two.
    if m.shape[0]>m.shape[1]:
        m = m.T
    ones, twos = [np.packbits(m==v,axis=1,bitorder='little') for v in (1,2)]
    basis={}
    for x,y in zip(ones,twos):
        a,b = int.from_bytes(x,'little'),int.from_bytes(y,'little')
        while a|b:
            k = ((a|b)&-(a|b)).bit_length()-1
            if (b>>k)&1:
                a,b = b,a
            if k not in basis:
                basis[k]=a,b
                break
            d,c=basis[k]
            u,v=~(a|b),~(c|d)
            a,b=(a&v)|(c&u)|(b&d),(b&v)|(d&u)|(a&c)
    return len(basis)


def profiles(t,left,right):
    n=t.shape[1]
    def augmented(indices):
        return np.column_stack((np.ones(len(t),dtype=np.uint8),t[:,indices]))
    x,y=augmented(left),augmented(right)
    z=x[:,:,None]*y[:,None,:]%3
    R,S,T=[],[],[]
    for j in range(n+1):
        a,b=3**j,3**(n-j)
        u=z.reshape(a,b,x.shape[1],y.shape[1])
        R.append(rank(u.reshape(a,-1)))
        S.append(rank(u.transpose(1,0,2,3).reshape(b,-1)))
        T.append(rank(u.transpose(0,2,1,3).reshape(a*x.shape[1],-1)))
    return R,S,T


def choices(ranks):
    R,S,T=ranks
    N=len(R)
    # Sites 0,1,...,n+1. Interval j runs from j to j+1.
    return {(l,r):prod(R[:l])*prod(T[l:r])*prod(S[r:])
            for l in range(N+1) for r in range(l,N+1)}


def summary(t,left,right):
    n=t.shape[1]
    p=profiles(t,left,right)
    c=choices(p)
    def best(test):
        return min((v,l,r) for (l,r),v in c.items() if test(l,r))
    i=best(lambda l,r:l==r)
    s=best(lambda l,r:l<r)
    return c[n+1,n+1],c[0,0],c[0,n+1],i,s,p


def label(idx):
    return ''.join(str(i+1) if i<9 else 'A' for i in idx) or '-'


def run(t):
    n=t.shape[1]
    I=list(range(n))
    for k in range(1,n+2):
        left,right=I[:k],I[k:]
        group=label(left)
        if k==n:
            group='single'
        if k==n+1:
            group='both'
            right=I
        R,L,E,one,two,p=summary(t,left,right)
        print(n,'pair',group,R,L,E,*one,*two,
              *(','.join(map(str,v)) for v in p),flush=True)


if __name__=='__main__':
    for path in sys.argv[1:]:
        run(table(path))
