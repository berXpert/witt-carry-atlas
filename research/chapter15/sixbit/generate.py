from itertools import combinations
from collections import Counter
from math import comb
def square(a):
    b=[0]*(2*len(a)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(a):
            b[i+j]+=x*y
    return b
def row(w):
    powers=[[1,1]]
    for j,c in enumerate(w+'0',1):
        powers=list(map(square,powers))
        n=1<<j
        a=[1+sum(int(d)<<i for i,d in enumerate(w[:j],1))]+[0]*(n-1)+[1]
        for i,b in enumerate(powers):
            for k,x in enumerate(b): a[k]-=x<<i
        assert all(x%n==0 for x in a)
        powers.append([x//n for x in a[:-1]])
    return [x%2 for x in powers[-1]]
def matrix(m):
    return [row(format(i,'0%db'%m)) for i in range(1<<m)]
if __name__=='__main__':
    M=matrix(6)
    with open('matrix.txt','w') as f:
        for r in M: print(''.join(map(str,r)),file=f)
    C=[sum((x^c[0])<<i for i,x in enumerate(c)) for c in zip(*M)]
    print(len(set(C)),[i for i,c in enumerate(C) if not c],Counter(min(c.bit_count(),64-c.bit_count()) for c in set(C)))
    print([[i for i,x in enumerate(C) if x==c] for c,n in Counter(C).items() if n>1])
    S=[60,61,64,68,74,76,89,106,118]
    P=[(i,j,[d for d,c in enumerate(C) if (c>>i^c>>j)&1]) for i,j in combinations(range(64),2)]
    print(sorted(P,key=lambda p:len(p[2]))[:4])
    bad=[(i,j,set(S)&set(p)) for i,j,p in P if len(set(S)&set(p))<2]
    print(bad, [d for d in range(128) if d not in S and all(M[i][d]!=M[j][d] for i,j,_ in bad)])
