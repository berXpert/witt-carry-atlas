"""Check lower witnesses using a subset that realizes D7's signature count."""
import src
from evaluate import key, decode
from itertools import combinations
from collections import defaultdict
from rows import silent


def census(path):
    D=defaultdict(dict)
    words=silent(17)
    assert len(words)==268
    with open(path) as f:
        for k,line in enumerate(f):
            w,r,i,a,b,*v=line.split()
            i=int(i)
            z=key(i,tuple(v))
            assert words[k%268]==w and decode(i,int(a),int(b),z)==int(r)
            D[i].setdefault(bytes([int(a),int(b)])+z,(int(r),w,k//268))
    assert k+1==12*268 and sum(map(len,D.values()))==60
    return D


def analyze(i,A):
    pairs=[(x,y) for x,y in combinations(A,2) if A[x][0]!=A[y][0]]
    if not pairs:
        return
    k,x,y=max((next(k for k,(u,v) in enumerate(zip(x,y)) if u!=v)-2,x,y)
              for x,y in pairs)
    end=i+(4374 if i<8000 else 2916)+k+1
    print('head',i,'signatures',len(A),'pairs',len(pairs),'cut',end)
    print('last',k,A[x],A[y],x[k+2],y[k+2])
    masks=defaultdict(list)
    for j in range(len(x)):
        mask=sum(1<<m for m,(x,y) in enumerate(pairs) if x[j]!=y[j])
        if mask:
            masks[mask].append(j-2)
    for n in range(1,4):
        covers=[]
        for c in combinations(masks,n):
            m=0
            for h in c:
                m|=h
            if m==(1<<len(pairs))-1:
                covers.append([masks[h] for h in c])
        if covers:
            break
    assert covers
    print('minimum',n,'options',covers)
    # Which slots cannot be dropped even if all others are supplied?
    for j in range(len(x)):
        witness=next(((A[u],A[v]) for u,v in pairs if u[j]!=v[j]
                      and u[:j]==v[:j] and u[j+1:]==v[j+1:]),None)
        if witness:
            print('indispensable',j-2,*witness)


if __name__=='__main__':
    for i,A in sorted(census(src.sys.argv[1]).items()):
        analyze(i,A)
