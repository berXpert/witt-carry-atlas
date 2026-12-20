"""Weighted polynomial proof for ternary Witt suffixes. Use Python 3.9+ with assertions."""
from fractions import Fraction as Q
from functools import cache
from collections import defaultdict
from math import comb
from pathlib import Path

A,B,C='0101101','011','01010110101'
S=C+"1"
# Weights are measured in 1/90 of the first input order.
M=90
@cache
def coefficient(b,i,k):
    def f(j):
        if k>3**j or (b=='0' and k!=3**j):
            return Q(0)
        sign=-1 if b=='2' and k%2==0 else 1
        return Q(sign*comb(3**j,k),3**j)
    x=f(i+1)-f(i)
    return x if x.numerator%3 else 0

def degree(b,i):
    return 3**i if b=='0' else (4 if i%2 else 2)*3**(i//2)

# Each 16-bit field records the exponent of one variable. All total
# degrees are bounded above by the maximum cutoff divided by M.
def multiply(X,Y,cap):
    r=defaultdict(int)
    for (a,p),u in X.items():
        for (b,q),v in Y.items():
            if a+b<=cap:
                r[a+b,p+q]+=u*v
    return r

# Entries are pairs of powers (u,v) of z0 and z3. z0 has weight M,
# z3 has actual weight 3*q*M for ratio q in the chosen input interval.
pre=[(1,0),(1,0),(2,0),(2,0)]
expected={
    A:pre+[(4,0),(12,0),(8,1),(16,2)],
    B:[(1,0),(1,0),(2,0),(0,1)],
    S:pre+[(4,0),(4,0),(8,0),(24,0),(24,1),(48,2),(48,2),(96,4),(216,0)]
}
def profile(q,even,i):
    return (q if i%2 else even if i else M)*3**(i//2)

def verify(word,left,right):
    q=Q(left,M)
    even=min(M,2*left//3)
    upper=[profile(right,min(M,2*right//3),i) for i in range(len(word)+1)]
    def wt(p,w):return sum(((p>>(16*i))&65535)*a for i,a in enumerate(w))
    exps=expected[word]
    n=len(exps)
    assert n==len(word)+1
    minimum=[a*M+3*b*left for a,b in exps]
    maximum=[a*M+3*b*right for a,b in exps]
    lower=[profile(left,even,i) for i in range(n)]
    cut=maximum.copy()
    for j in reversed(range(len(word))):
        for k in range(j+1,n):
            p=degree(word[j],k-j-1)
            cut[j]=max(cut[j],cut[k]-(p-1)*minimum[j])
    assert max(cut)//M<65536
    rows=[defaultdict(int) for _ in range(n)]
    print(q,word,'cutoffs',cut)
    for j in range(n):
        X={}
        for key,c in rows[j].items():
            c=Q(c)
            if c.numerator%3==0:continue
            if c.denominator!=1:
                # Include fractional terms in the incoming row remainder.
                # Keep its leading degree unchanged for j=3.
                assert key[0]>=lower[j] and wt(key[1],upper)>=upper[j] and (j!=3 or key[0]>3*right), (j,key,c)
            else:X[key]=int(c)%3
        if lower[j]<=cut[j]:
            X[lower[j],1<<(16*j)]=1
        a,b=exps[j]
        lead=X.pop((minimum[j],a+(b<<48)))
        assert lead in (1,2)
        # Compare affine bounds at both endpoints. The left endpoint 4/3 is open.
        for t,p in X:
            if t<=maximum[j]:
                assert wt(p,lower)==t
                assert (t>minimum[j] or (t==minimum[j] and left==120)) and wt(p,upper)>maximum[j],(word,j,t,p,minimum[j],wt(p,upper),maximum[j])
        X[minimum[j],a+(b<<48)]=lead
        print(j,minimum[j],maximum[j],len(X),lead,a,b)
        if j==n-1:break
        d=minimum[j]
        for k in range(j+1,n):
            i=k-j-1
            start=degree(word[j],i)
            if start*d>cut[k]:continue
            power=X
            for l in range(1,min(3**(i+1),cut[k]//d)+1):
                if l>1:
                    power=multiply(power,X,cut[k]-max(0,start-l)*d)
                f=coefficient(word[j],i,l)
                if f:
                    for key,c in power.items():
                        if key[0]<=cut[k]:rows[k][key]-=c*f


def minima(word, orders, i, incoming):
    """All sources for output row i, with i=1 or 2 as parity bases."""
    length=len(word)
    terms=[(degree(b,i+length-1-j)*orders[j],j) for j,b in enumerate(word)]
    terms.extend((v,-1-j) for j,v in enumerate(incoming(i+length)))
    return sorted(terms)


def check_seed(w,orders,e):
    assert len(orders)==len(w)+1
    d=orders[-1]
    odd=minima(w,orders,1,lambda i:[degree(b,i) for b in '01'])
    even=minima(w,orders,2,lambda i:[degree(b,i) for b in '01'])
    assert odd[0][0]==e<odd[1][0] and odd[0][1]>=0 and w[odd[0][1]]=='1'
    assert even[0][0]>=min(3*d,2*e)
    assert Q(4,3)<Q(e,d)<=Q(8,5)
    return w,d,e

def getseeds():
    seeds={}
    for text in Path('allseeds.txt').read_text().split('seed ')[1:]:
        lines=text.splitlines()
        w=lines[0]
        orders=[]
        for k,line in enumerate(lines[1:-1]):
            idx,t,lead=map(int,line.split())
            assert idx==k and t>0 and lead in (1,2)
            orders.append(t)
        e=int(lines[-1].split()[1])
        seeds[Q(e,orders[-1])]=check_seed(w,orders,e)
    assert set(seeds)=={Q(8,5),Q(3,2),Q(14,9),Q(53,36),Q(161,108)}
    for r in (Q(53,36),Q(161,108)):
        seeds[2/r]=apply(seeds[r],'B')
    return seeds

def apply(state,path):
    w,d,e=state
    for label in path.replace('P','AB'):
        r=Q(e,d)
        assert Q(4,3)<r<=Q(8,5)
        if label=='A':w,d,e=w+A,16*d+6*e,36*d
        elif label=='B':
            assert r<Q(3,2)
            w,d,e=w+B,3*e,6*d
        else:
            assert label=='S'
            w,d,e=w+S,216*d,288*d+36*e
        assert Q(4,3)<Q(e,d)<=Q(8,5)
    return w,d,e

def positive_rows(word,q):
    orders=[a+3*b*q for a,b in expected[word]]
    incoming=lambda i:[(q if i%2 else min(1,2*q/3))*3**(i//2)]
    odd=minima(word,orders,1,incoming)
    even=minima(word,orders,2,incoming)
    D,E=orders[-1],{A:36,B:6,S:288+36*q}[word]
    first={A:3,B:1,S:10}[word]
    assert odd[0]==(E,first) and odd[1][0]>E and word[first]=='1'
    # The required even lower bound is 2E for A,B and 3D for S.
    assert even[0][0]>=(3*D if word==S else 2*E)
    assert E<3*D
    print('rows',word,q,'out',D,E,'even bound',even[0][0])

if __name__=='__main__':
    for word in (A,B,S):
        for l,h in ((120,135),(135,144)):
            if word==B and l==135:continue
            verify(word,l,h)
            for edge in (l,h):positive_rows(word,Q(edge,M))
    seeds=getseeds()
    for q,state in seeds.items():print('seed',q,*state)
    state=seeds[Q(8,5)]
    for name in 'ASABAAS':
        state=apply(state,name)
        w,d,e=state
        print(name,len(w),d,e,Q(e,d))
    print(w)
    assert len(w)==67 and (d,e)==(21158324305920,33324360781824)
    assert 40*e==63*d
