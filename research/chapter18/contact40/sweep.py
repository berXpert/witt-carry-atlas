from collections import Counter,defaultdict
from functools import lru_cache
from math import comb
import sys


@lru_cache(None)
def action(n,d,i,a):
    return [[(j+m*i,comb(d+j,m)*a**m%3)
             for m in range(1,1+(n-j-1)//i) if comb(d+j,m)%3]
            for j in range(n)]


def step(X,d,i,a,project=True):
    if not a:return X
    out=list(X)
    matrices=action(len(X),d,i,a)
    for j,v in enumerate(X):
        if v:
            for r,b in matrices[j]:
                if not project or (d+r)%3:out[r]=(out[r]+b*v)%3
    return bytes(out)


def bound(j):
    a=1620+j
    b=1
    while not a%3:
        a//=3
        b*=3
    return b


def match(k,H,R,G,S):
    n=len(R)
    shifts=[(j,bound(j)) for j,c in enumerate(R) if c]
    d=2268+k
    stack=[(1,H,R,())]
    while stack:
        i,X,Y,path=stack.pop()
        m=min(n,min(j+i*b for j,b in shifts))
        if Y[:m]!=S[:m]:continue
        if m==n:return path
        assert i<len(X)
        choices=[(G[i]-X[i])*d*X[0]%3] if (d+i)%3 else range(3)
        for a in choices:
            stack.append((i+1,step(X,d,i,a),step(Y,1620,i,a,False),path+(a,)))


def flip(X,d):
    return bytes((-a)%3 if (i+d)%2 else a for i,a in enumerate(X))


def main():
    keys=defaultdict(set)
    D=defaultdict(set)
    ambiguous={152,155,188,190,191,196}
    with open(sys.argv[1],'rb') as f:
        for _ in range(245760):
            x,s,k,h,t=f.read(5)
            k+=100
            keys[x,s,k,h].add(t)
            if k not in ambiguous:continue
            H=bytes(c if (i+k)%3 else 0 for i,c in enumerate(f.read(30)))
            R=f.read(324-k)
            assert H[0]==h and len(R)==324-k and R[0]
            assert all(j+bound(j)>=81 for j,c in enumerate(R[:81]) if c)
            r=next((i for i,c in enumerate(R) if i%3 and c),0)
            key=x,s,k,h,r,R[r],R[:81]
            D[key].add((H,R,t))
        assert not f.read()
    assert {k for (_,_,k,_),v in keys.items() if len(v)>1}==ambiguous
    print(len(keys),sum(map(len,keys.values())))
    stats=Counter()
    for key,table in D.items():
        k=key[2]
        for H,R,t in table:
            for G,S,v in table:
                if t>=v:continue
                stats[k]+=1
                assert match(k,H,R,G,S) is None
    print(sorted(stats.items()))


if __name__=='__main__':main()
