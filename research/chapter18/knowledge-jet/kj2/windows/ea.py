"""Separate k=190,191 via E and e/a under both orientations."""
from collections import Counter, defaultdict
import sys
sys.path.insert(0,'../../../contact40')
from sweep import step, flip


def weight(j):
    d=324+j
    b=1
    while d%3==0:
        b*=3
        d//=3
    return b


def possible(k,E,T,G,S):
    shifts=[(j,weight(j)) for j,c in enumerate(T) if c]
    d=648+k
    stack=[(1,E,T)]
    while stack:
        i,X,Y=stack.pop()
        m=min(len(Y),min(j+i*b for j,b in shifts))
        if Y[:m]!=S[:m]:
            continue
        if m==len(Y):
            return True
        assert i<len(X)
        choices=[(G[i]-X[i])*d*X[0]%3] if (d+i)%3 else range(3)
        for a in choices:
            stack.append((i+1,step(X,d,i,a),step(Y,324,i,a,False)))
    return False


def collect(data):
    groups=defaultdict(set)
    counts=Counter()
    while info:=data.read(4):
        x,s,t,k=info
        assert k in (190,191)
        counts[k]+=1
        E,T=data.read(30),data.read(324-k)
        assert E[0] and T[0] and len(T)==324-k
        assert all(j+weight(j)>=81 for j,c in enumerate(T[:81]) if c)
        for sign in (1,-1):
            G,S=(E,T) if sign==1 else (flip(E,k),flip(T,324))
            r=next((j for j,c in enumerate(S) if j%3 and c),0)
            groups[x,s,k,G[0],S[:81],r,S[r]].add((G,S,t,sign))
    print('parents',sorted(counts.items()))
    return groups


with open(sys.argv[1],'rb') as data:
    groups=collect(data)
stats=Counter()
for key,group in groups.items():
    k=key[2]
    for E,T,t,sign in group:
        if sign!=1:continue
        for G,S,u,target in group:
            if t>=u:continue
            stats[k,target]+=1
            assert not possible(k,E,T,G,S)
print('groups',len(groups),'excluded comparisons',sorted(stats.items()))
