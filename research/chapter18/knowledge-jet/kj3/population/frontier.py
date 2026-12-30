"""Check only the KJ2 exceptional heads at the two proposed E,A cuts."""
from collections import Counter, defaultdict
from functools import lru_cache
import sys

sys.path.insert(0,'../../../contact40')
from sweep import flip, step

cut={190:317,191:320}
step=lru_cache(maxsize=50000)(step)


def weight(j):
    b=1
    while (324+j)%(3*b)==0:
        b*=3
    return b


@lru_cache(None)
def shifts(T):
    return [(j,weight(j)) for j,c in enumerate(T) if c]


def possible(k,E,T,G,S,used):
    d=648+k
    n=len(T)
    terms=shifts(T)
    stack=[(1,E,T)]
    while stack:
        i,X,Y=stack.pop()
        m=min(n,min(j+i*b for j,b in terms))
        if Y[:m]!=S[:m]:
            continue
        if m==n:
            return True
        if (d+i)%3:
            assert i<len(X)
            used[k]=max(used[k],i)
            choices=[(G[i]-X[i])*d*X[0]%3]
        else:
            choices=range(3)
        for a in choices:
            stack.append((i+1,step(X,d,i,a),step(Y,324,i,a,False)))
    return False


def collect(data):
    groups=defaultdict(set)
    counts=Counter()
    while info:=data.read(4):
        x,s,t,k=info
        assert k in cut and t in (0,1,2)
        counts[k,t]+=1
        E,T=data.read(30),data.read(324-k)
        assert E[0] and T[0] and len(T)==324-k
        if t==1: # KJ2 distinguishes these by J at 72
            continue
        T=T[:cut[k]-k]
        assert all(j+b>=81 for j,b in shifts(T))
        for sign in ((1,-1) if t==2 else (1,)):
            G,S=(E,T) if sign==1 else (flip(E,k),flip(T,324))
            # First noncube is compared only inside the clipped T.
            r=next((j for j,c in enumerate(S) if j%3 and c),0)
            groups[x,s,k,G[0],S[:81],r,S[r]].add((G,S,t,sign))
    assert sum(counts.values())==34554
    print('parents by k and H[2268]',sorted(counts.items()))
    return groups


with open(sys.argv[1],'rb') as data:
    groups=collect(data)
stats=Counter()
used=Counter()
for key,group in groups.items():
    k=key[2]
    for E,T,t,sign in group:
        if t!=0:
            continue
        for G,S,u,target in group:
            if u!=2:
                continue
            stats[k,target]+=1
            assert not possible(k,E,T,G,S,used)
print('cuts',sorted(cut.items()))
print('groups',len(groups))
print('excluded comparisons by k and target sign',sorted(stats.items()))
print('last E offset used to force an elementary change',sorted(used.items()))
