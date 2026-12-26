"""Binary capacity for distinct ordinary informative degrees, augmented vector."""
from pathlib import Path
import sys
from math import prod
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'chapter15/sixbit'))
from generate import matrix
from probes import probes

def rank(xs):
    p={}
    for x in xs:
        while x:
            k=x.bit_length()
            if k not in p:
                p[k]=x
                break
            x^=p[k]
    return len(p)

def rows(x,b):
    mask=(1<<b)-1
    while x:
        yield x&mask
        x>>=b

def profiles(m,C,A):
    R,S=[],[]
    for j in range(m+1):
        b=2**(m-j)
        L=[(1<<2**m)-1]+[C[d] for d in A]
        S.append(rank(y for x in L for y in rows(x,b)))
        R.append(rank(sum(((v>>(i*b))&((1<<b)-1))<<(k*b) for k,v in enumerate(L)) for i in range(2**j)))
    return R,S,[prod(R[:s]+S[s:]) for s in range(m+2)]

def dist(m,C,A):
    T=[sum(((C[d]>>i)&1)<<k for k,d in enumerate(A)) for i in range(2**m)]
    return min(((u^v).bit_count(),i,j) for i,u in enumerate(T) for j,v in enumerate(T[:i]))

def derivative(x,m):
    return sum((((x>>(2*i))^(x>>(2*i+1)))&1)<<i for i in range(2**(m-1)))

def packed(m):
    # Squaring h times gains h bits of precision, so each newly
    # computed coordinate can be kept modulo 2. Use 48-bit lanes.
    n=m+1
    assert n<=13 and (2**n+1)*2**(2*n+2)<2**48
    unit=sum(1<<(48*i) for i in range(2**n+1))
    out=[]
    for w in range(2**m):
        old=[1+(1<<48)]
        for j in range(1,n+1):
            # Keep j+1 bits of powers. Future squaring gains one bit.
            mask=unit*((1<<(j+1))-1)
            old=[x*x & mask for x in old]
            rhs=(unit<<(2*n+2))+(1<<(48*2**j))+1
            rhs+=sum(((w>>(m-i))&1)<<i for i in range(1,min(j,m)+1))
            rhs-=sum(x<<i for i,x in enumerate(old))
            assert not rhs & (unit*((1<<j)-1))
            old.append((rhs>>j)&unit)
        out.append(old[-1].to_bytes(6*(2**n+1),'little')[::6])
    return out

def run(m,prev):
    M=packed(m)
    if m<=7: assert [list(r[:-1]) for r in M]==matrix(m)
    raw={d:sum(v<<i for i,v in enumerate(c)) for d,c in enumerate(zip(*M))}
    assert all(derivative(x,m)==prev.get(d,0) for d,x in raw.items())
    C={d:x for d,x in raw.items() if x not in (0,2**(2**m)-1)}
    s=(m+1)//2
    P=[2**(m+1)-2**i-(m+1-i) for i in range(1,m+1)]
    R,S,cost=profiles(m,C,P)
    assert R[:s]==[2**j for j in range(s)]
    assert S[s:]==[1+2**(m-1-j) for j in range(s,m)]+[1]
    assert cost[s]==min(cost) and cost.count(cost[s])==1
    def fits(d,j):
        b=2**(m-1-j)
        return all(y in (0,2**b-1) for y in rows(prev.get(d,0),b))
    A=sorted(d for d in C if fits(d,s))
    assert set(P)<=set(A)
    assert min(profiles(m,C,A)[2])==cost[s]
    extras=sorted(set(C)-set(A))
    best=[]
    for d in extras:
        t=2**(m-s-1)
        # Mod out constants in the suffix derivative space.
        h=rank(y^(2**t-1 if y&1 else 0) for y in rows(prev[d],t))
        assert h>=1
        if h==1 and fits(d,s+1):best.append(d)
    first=cost[s]//S[s]*(S[s]+1)
    assert min(cost[s+1:])>=first
    assert best and set(extras)
    assert min(profiles(m,C,A+[best[0]])[2])==first
    print('m, informative, site, product, globally affine, free, distance/witness, next product, example')
    dimension=rank([2**(2**m)-1]+[C[d] for d in A])
    assert dimension==2**(m-1)+2**s
    # Scheduled high minors of X_(m+1) and of the previous X_m.
    def degree(n,a):
        r=(a&-a).bit_length()
        return 2**n-1-sum(2**(i+1)-1 for i in range(a.bit_length()) if (a>>i)&1)-(n-r)
    H=[degree(m+1,a) for a in range(1,2**(m-1))]
    J=[2**m-1]+[degree(m,a) for a in range(1,2**s)]
    assert set(H+J)<=set(A) and rank([2**(2**m)-1]+[C[d] for d in H+J])==dimension
    print("span dimension",dimension,"ambient bound",2**(m-1)+2**s)
    print(m,len(C),s,cost[s],sum(fits(d,0) for d in C),len(A),dist(m,C,A),first,best[0])
    print('free degrees',*A)
    if m>=6:
        assert len(probes(m))==2*m-3
        Q=probes(m)
        assert set(Q)<=set(A) and dist(m,C,Q)[0]>=2
        Z=[Q]+[[x for x in Q if x!=d] for d in Q]
        counts=Counter(min(profiles(m,C,B)[2]) for B in Z)
        assert counts=={cost[s]:len(Z)}
        print("protected and deletions",counts)
        print('site products: pivots, protected, maximal')
        for B in (P,Q,A):print(*profiles(m,C,B)[2])
    return raw

if __name__=='__main__':
    prev={d:sum(v<<i for i,v in enumerate(c)) for d,c in enumerate(zip(*packed(3)))}
    for m in range(4,1+int(sys.argv[1])):prev=run(m,prev)
