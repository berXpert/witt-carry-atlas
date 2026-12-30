"""Classify tangent E-prefix requirements for separately supplied E'/A'."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
import sys

sys.path[:0]=['../../../contact38','../../../contact40']
from abstract import law
from sweep import step

step=lru_cache(maxsize=50000)(step)


def suffixes():
    for b,a,c,p,q in product((1,2),repeat=5):
        s=(b-a-p)%3
        if s:
            hits=tuple(law(b,a,c,p,q,3-s,j) for j in (1,2))
            yield 3-b,s,hits


@lru_cache(None)
def shifts(T):
    terms=[]
    for j,c in enumerate(T):
        if c:
            b=1
            while (324+j)%(3*b)==0:
                b*=3
            terms.append((j,b))
    return terms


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
        if i<len(X) and (d+i)%3:
            used[k]=max(used[k],i)
            choices=[(G[i]-X[i])*d*X[0]%3]
        else:
            choices=range(3)
        for a in choices:
            stack.append((i+1,step(X,d,i,a),step(Y,324,i,a,False)))
    return False


def length(x,s,k,c,n):
    # Candidate upper bounds including the supplied leading term.
    if k==188 and c==1 and n<123:
        return 6
    if k==190 and c==1 and (x==2 or n<129):
        return 4
    if k==191:
        if c==s:
            return 4
        if n<122:
            return 3
    return 1


def collect(data,limit,cut):
    groups=defaultdict(set)
    pooled=defaultdict(set)
    counts=Counter()
    tail=list(suffixes())
    assert len(tail)==24
    for _ in range(320*32):
        for x,s,hits in tail:
            X,S,k=data.read(3)
            assert (x,s)==(X,S)
            if k==197:
                pooled[x,s].add(hits)
                counts[1]+=1
                continue
            E,T=data.read(6),data.read(324-k)
            assert len(T)==324-k and E[0] and T[0]
            n=min(limit,cut-k)
            L=length(x,s,k,E[0],n)
            counts[L]+=1
            E,T=E[:L],T[:n]
            assert all(j+b>=81 for j,b in shifts(T))
            r=next((j for j,c in enumerate(T) if j%3 and c),0)
            groups[x,s,k,E[0],T[:81],r,T[r]].add((E,T,hits))
    assert not data.read() and sum(counts.values())==245760
    assert len(pooled)==4 and all(len(rows)==1 for rows in pooled.values())
    print('length cap',limit,'cut',cut,'rows per E length',sorted(counts.items()))
    return groups


def check(groups):
    stats=Counter()
    used=Counter()
    for key,group in groups.items():
        k=key[2]
        for E,T,hits in group:
            for G,S,other in group:
                if hits>=other:
                    continue
                stats[k]+=1
                assert not possible(k,E,T,G,S,used)
    print('groups',len(groups),'excluded comparisons',sorted(stats.items()),
          'last E offset forced',sorted(used.items()))


# Sweep at every proposed drop and at the two full raw cuts.
for limit,cut in [(120,311),(122,324),(123,311),(129,324),(324,311),(324,324)]:
    with open(sys.argv[1],'rb') as data:
        check(collect(data,limit,cut))
