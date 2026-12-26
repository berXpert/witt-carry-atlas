"""Minimum expanded term count for three quadratic checks on a,b,c,d."""
from itertools import product
import numpy as np
from plane import pairs, projection


def monomials(s):
    x=list(map(int,s))
    return x+[a*b for i,a in enumerate(x) for b in x[i:]]


def schedule(s):
    a,b,c,d=map(int,s)
    t=c*c+d*d
    return ((a-b+d+t)%3, (a+d+a*d+b*b-b*d+t)%3, (a+b+d+a*d+b*d+t)%3)


for u,v,delta in pairs:
    x,y=map(schedule,(projection[u],projection[v]))
    for r in (1,2,3):
        assert len(delta)+sum(a!=b for a,b in zip(x[:r],y[:r]))>r

# The 14 columns are a,b,c,d,aa,ab,ac,ad,bb,bc,bd,cc,cd,dd.
A=np.array([np.subtract(monomials(projection[u]),monomials(projection[v]))%3
            for u,v,_ in pairs],dtype='int16')
d=np.array([len(z) for u,v,z in pairs])
half=np.array(list(product(range(3),repeat=7)),dtype='int16')
right=half@A[d==1,7:].T
candidates=[]
for left in half:
    values=(left@A[d==1,:7].T+right)%3
    for x in half[values.all(1)]:
        z=tuple(left)+tuple(x)
        if next(t for t in z if t)==1:
            candidates.append(z)
C=np.array(sorted(candidates,key=np.count_nonzero))
hit=C@A.T%3!=0
assert len(C)==4320
allmask=(1<<len(C))-1
masks=[int.from_bytes(np.packbits(a,bitorder='little').tobytes(),'little') for a in hit.T]


def intersect(indices):
    bits=allmask
    for k in indices:
        bits &= masks[k]
    return bits


# A distance-two pair must be hit by at least two checks.
# Thus every pair of checks must cover all such witnesses.
neighbors=[intersect(np.flatnonzero((d==2)&~m)) for m in hit]
count=0
best=100
fixed=np.array([1]*4+[0]*10)
fixed_index,=np.flatnonzero((C==fixed).all(1))
for i,N in enumerate(neighbors):
    rest=N & (allmask<<i)
    while rest:
        bit=rest&-rest
        j=bit.bit_length()-1
        rest-=bit
        count+=1
        possible=N & neighbors[j] & (allmask<<j)
        if not possible:continue
        possible &= intersect(np.flatnonzero((d==3)&~hit[i]&~hit[j]))
        if possible:
            assert fixed_index not in (i,j) and not possible & (1<<int(fixed_index))
            # Indices are sorted by cost. The first completion is cheapest.
            k=(possible&-possible).bit_length()-1
            best=min(best,np.count_nonzero(C[[i,j,k]]))
assert count==664848 and best==19
print('quadratic candidates, compatible pairs, minimum terms',len(C),count,best)
