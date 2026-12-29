"""K4 in the unit-normalized P variable, with an independent polynomial test."""
from itertools import product
from collections import Counter

def negative(w):
    b=int(w[0])
    k=len(w)//2
    r=[-b%3]+[0]*(k+1)
    for p,q in zip(map(int,w[1::2]),map(int,w[2::2])):
        r[0]=(r[0]+p)%3
        d=[-q*r[0]*a for a in r]
        d[0]+=p
        for j in range(1,len(r)):
            r[j]=(r[j]-sum(d[i]*r[j-1-i] for i in range(j)))%3
    s=-r[0]%3
    if not s:return None
    M=18*3**k
    for i in range(k+1):
        c=(r[i+1]+s*r[i]-(i==0))%3
        if c:return 15*M-M//3**i,c*s*(-b)**((i+1)%2)%3
    return 15*M,0


def walk(n,limit,N,D,w):
    s=-N[0]%3
    if s:
        c=[(N[i]+s*D[i]+(s*N[i-1]-D[i-1] if i else 0))%3
           for i in range(n+2)]
        assert not c[0]
        hit=next((i for i in range(n+1) if c[i+1]),None)
        M=18*3**n
        x=3-int(w[0])
        a=(15*M,0) if hit is None else (15*M-M//3**hit,c[hit+1]*s*x**(hit+1)%3)
        if n<=6:assert a==negative(w)
        yield n,w,a
    if n==limit:return
    for p in (1,2):
        A=[(x+p*y)%3 for x,y in zip(N,D)]
        for q in (1,2):
            B=[(y+p*u-q*A[0]*v)%3 for y,u,v in zip(D,[0]+D,[0]+A)]
            yield from walk(n+1,limit,A,B,w+str(p)+str(q))


if __name__=='__main__':
    data={};counts=Counter();silent=Counter()
    for b in (1,2):
        for n,w,a in walk(0,8,[3-b]+[0]*9,[1]+[0]*9,str(b)):
            if n==6:data[w]=a
            counts[n]+=1
            if not a[1]:silent[n]+=1
    old={w:(int(h),int(c)) for w,_,h,c in
         (line.split() for line in open('../contact41/eighteen.txt') if line[0]!='[')}
    assert data==old
    for i in range(9):print(6+2*i,counts[i],silent[i])
