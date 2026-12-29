"""Positive insertion decoding and two-step shifts."""
import sys
sys.path.insert(0,'../mid44')
import check44 as old
from check44 import (basis,span,bracket,product,times,zero,I,add,diff,matrix,direct)
from collections import defaultdict

def rawjet(w,n):
    return tuple(tuple(c%3 for c in row) for row in matrix(w,n))

def mul(X,Y):
    out=[zero]*len(X)
    for i,x in enumerate(X):
        if x==zero:continue
        for j in range(len(X)-i):
            if Y[j]!=zero:out[i+j]=add(out[i+j],times(x,Y[j]))
    return tuple(out)

def insertions():
    unit=(I,)+(zero,)*4
    letters=[rawjet(direct(i,1),4) for i in range(2)]
    pulses=[rawjet(direct(i,3),4) for i in range(2)]
    fibers=defaultdict(set)
    for data in product(letters,repeat=12):
        left=[unit]
        right=[unit]
        for a,b in zip(data,reversed(data)):
            left.append(mul(left[-1],a))
            right.append(mul(b,right[-1]))
        base=left[-1]
        readings=tuple(mul(mul(left[j],u),right[12-j])
                       for j in range(1,13) for u in pulses)
        assert all(v[:3]==base[:3] for v in readings)
        fibers[base].add(readings)
    assert sum(map(len,fibers.values()))==4096
    largest=fibers[min(fibers,key=lambda x:(-len(fibers[x]),x))]
    counts=[len({v[j] for v in largest}) for j in range(24)]
    assert max(counts)>1
    print('baselines',len(fibers),'largest',len(largest),'counts',*counts)

def shifts():
    for D in span(basis)-{zero}:
        assert span(bracket(bracket(bracket(bracket(D,A),B),C),E)
                    for A,B,C,E in product(basis,repeat=4))==span(basis)
    print('four brackets',26)
    def sandwich(X,U):
        return mul(mul(X,U),mul(X,X))
    starts={ij:rawjet(w,18) for ij,w in old.starts.items()}
    count=0
    for a,b,c,e in product(range(3),repeat=4):
        U,V,P,Q,R=[rawjet(w,18) for w in (direct(a,3),direct(b,2),
                    direct(c,1),direct(c,1)*2,direct(e,1))]
        vals={}
        for ij,X in starts.items():
            W=sandwich(sandwich(X,U),V)
            W=mul(sandwich(W,P),Q)
            vals[ij]=sandwich(W,R)
        for d,D,hi,lo in [(8,basis[0],(2,1),(1,1)),(11,basis[1],(1,2),(1,1)),
                          (11,basis[1],(2,2),(2,1))]:
            z=d+7
            assert vals[hi][:z]==vals[lo][:z]
            for t in (a,b,c,e):D=bracket(D,basis[t])
            assert diff(vals[hi][z],vals[lo][z])==D
            count+=1
    print('positive changes',count)
insertions()
shifts()
