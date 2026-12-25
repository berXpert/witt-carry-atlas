from generate import *
from itertools import product
M=matrix(6)
assert M==[list(map(int,r.strip())) for r in open('matrix.txt')]
S=(60,61,64,68,74,76,89,106,118)
def deletion(M,S):
    for d in S:
        a=Counter(tuple(r[i] for i in S if i!=d) for r in M)
        print(d,len(a),end=' / ')
        assert len(a)==len(M)
    print()
def masks(M):
    return [sum((M[i][d]!=M[j][d])<<k for k,(i,j) in enumerate(combinations(range(len(M)),2))) for d in range(len(M[0]))]
C=masks(M)
assert [i for i,x in enumerate(C) if x]==list(range(1,121))
full=(1<<2016)-1
def cover(A):
    once=twice=0
    for d in A:
        twice|=once&C[d]
        once|=C[d]
    return once,twice
for i,j in combinations(range(64),2):
    D=[d for d in S if M[i][d]!=M[j][d]]
    if len(D)<2: print(format(i,'06b'),format(j,'06b'),D)
repairs=[d for d in range(1,121) if d not in S and cover(S+(d,))[1]==full]
print('repairs',len(repairs),repairs)
deletion(M,S+(63,))
rest=set(range(1,121))-set(S)
for k in range(1,4):
    count=0
    for keep in combinations(S,9-k):
        a,b=cover(keep)
        for extra in combinations(rest,k):
            x,y=cover(extra)
            assert b|y|(a&x)!=full
            count+=1
    print('replacements',k,count,flush=True)
