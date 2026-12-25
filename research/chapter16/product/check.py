"""Rank over F3 of raw products of two blocks of the numeric probes."""
from pathlib import Path
from math import log2,prod
import sys
import numpy as np


def rank(a):
    """Pack rows into disjoint masks for 1 and 2. Pivot at the highest bit."""
    if len(a)>a.shape[1]:
        a=a.T
    first=np.packbits(a==1,axis=1)
    second=np.packbits(a==2,axis=1)
    basis={}
    for u,v in zip(first,second):
        x,y=int.from_bytes(u,'big'),int.from_bytes(v,'big')
        while x|y:
            i=(x|y).bit_length()-1
            if i not in basis:
                basis[i]=(x,y) if x>>i else (y,x)
                break
            a,b=basis[i]
            if x>>i:
                a,b=b,a
            s,t=~(x|y),~(a|b)
            x,y=(x&t)|(a&s)|(y&b),(y&t)|(b&s)|(x&a)
    return len(basis)


def cuts(table,k):
    n=table.shape[1]
    # Order of axes: prefix, suffix, left reading, right reading.
    tensor=(table[:,:k,None]*table[:,None,k:])%3
    left,right,split=[],[],[]
    for j in range(n+1):
        p,q=3**j,3**(n-j)
        raw=tensor.reshape(p,q,k,n-k)
        left.append(rank(raw.transpose(1,0,2,3).reshape(q,-1)))
        right.append(rank(raw.reshape(p,-1)))
        split.append(rank(raw.transpose(0,2,1,3).reshape(p*k,-1)))
    return left,right,split


def bound(n,k,j):
    if j==0:return k
    if j==n:return n-k
    if j>=k:return min(3**j-3**(j-k),j-k+1+(3**(n-j)-1)//2)
    m=k-j
    return min((m+1)*3**j-1,
               3**m*((3**(n-k)-1)//2)+3**(m-1)+1)


def certificate(n,table):
    if n not in (3,5): return
    k=(n+1)//2
    for x in range(3**(k-1)):
        i=(3*x+1)*3**(n-k)
        v=list(map(int,table[i]))
        d=(1+v[2]) if n==3 else (v[4]+int(table[i+3,4])-v[3])
        assert d%3 == int(not any(v[:k])) == int(x==(0 if n==3 else 8))


def report(n,folder):
    table=np.loadtxt(folder/f'table14-{n}',dtype='S').tolist()
    assert len(set(table))==len(table)==3**n
    table=np.frombuffer(b''.join(table),dtype=np.uint8).reshape(-1,n)-48
    assert table.max()==2
    certificate(n,table)
    for k in range(1,n):
        a,b,c=cuts(table,k)
        assert a[0]==b[n]==k*(n-k)
        assert c[0]==k and c[n]==n-k
        for j,r in enumerate(c):
            deficit=int((n,k,j) in [(3,2,1),(5,3,2)])
            assert r==bound(n,k,j)-deficit
        costs=[prod(b[:i])*prod(a[i:]) for i in range(n+2)]
        i=min(range(len(costs)), key=costs.__getitem__)
        assert costs[i]<prod(c)
        assert costs[(n+1)//2]==costs[i]
        print(n,k,' '.join(map(str,c)),'|',*[f'{log2(x):.4f}' for x in [prod(c),costs[0],costs[-1],costs[i]]],i,flush=True)


if __name__=='__main__':
    for n in range(3,11):
        report(n,Path(sys.argv[1]))
