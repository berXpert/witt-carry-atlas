"""Weighted polynomial proof for ternary Witt suffixes. Use Python 3.9+ with assertions."""
from fractions import Fraction as Q
from functools import cache
from collections import defaultdict
from math import comb
from pathlib import Path

A,B,C='0101101','011','01010110101'
S,T=C+'1',A+B+C+'1'
seed17='12'+C+'1'+A
seed5='102011001101'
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

def verify(word, low, bounds=None):
    # High q in [14/9,8/5] or low q in [7/5,64/45].
    left,right,even=(126,128,84) if low else (140,144,90)
    if bounds: left,right=bounds
    if low and left>=132: even=88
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
    print('low' if low else 'high',word,'cutoffs',cut)
    for j in range(n):
        X={}
        for key,c in rows[j].items():
            c=Q(c)
            if c.numerator%3==0:continue
            if c.denominator!=1:
                # Include fractional terms in the incoming row remainder.
                # Keep its leading degree unchanged for j=3.
                assert key[0]>=lower[j] and (j!=3 or key[0]>3*right), (j,key,c)
            else:X[key]=int(c)%3
        if lower[j]<=cut[j]:
            X[lower[j],1<<(16*j)]=1
        a,b=exps[j]
        lead=X.pop((minimum[j],a+(b<<48)))
        assert lead in (1,2)
        # Every competing monomial is later even at its smallest possible
        # weight compared with the largest weight of the proposed lead.
        assert all(t>maximum[j] for t,p in X), (j,maximum[j],min(X))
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

if __name__=='__main__':
    for args in [(A,False),(B,True),(S,True,(126,127)),(S,True,(127,128)),*( (S,False,(i,i+1)) for i in range(140,144) )]:
        verify(*args)

def minima(word, orders, i, incoming):
    """All sources for output row i, with i=1 or 2 as parity bases."""
    length=len(word)
    terms=[(degree(b,i+length-1-j)*orders[j],j) for j,b in enumerate(word)]
    terms.extend((v,-1-j) for j,v in enumerate(incoming(i+length)))
    return sorted(terms)

def check_rows(word, low, q):
    # Endpoint tests suffice as all compared weights are affine in q.
    even=Q(14,15) if low else Q(1)
    def incoming(i):
        return [(q if i%2 else even)*3**(i//2)]
    orders=[a+3*b*q for a,b in expected[word]]
    m=orders[-1]
    y=Q(36) if word==A else Q(6) if word==B else 288+36*q
    first={A:3,B:1,S:10}[word]
    odd=minima(word,orders,1,incoming)
    even_terms=minima(word,orders,2,incoming)
    assert odd[0]==(y,first) and odd[1][0]>y and word[first]=='1'
    need=m if word==S else Q(14,15)*m
    assert even_terms[0][0]>=3*need
    if word==S:
        # The pre-final response has weight m_pre, row 1 has order m.
        assert m<2*orders[-2] and y<2*m
    assert y<3*m
    print('rows',word,q,'out',m,y,'even/3 >=',Q(even_terms[0][0],3),'odd source',first)

def check_seed(word,name,first,d,e,low):
    lines=Path(name).read_text().splitlines()
    orders=[]
    for j,line in enumerate(lines[:-1]):
        idx,t,lead=map(int,line.split())
        assert idx==j and t>0 and lead in (1,2)
        orders.append(t)
    assert orders[len(word)]==d
    odd=minima(word,orders,1,lambda i: [degree(b,i) for b in '01'])
    even=minima(word,orders,2,lambda i: [degree(b,i) for b in '01'])
    assert odd[0]==(e,first) and odd[1][0]>e and word[first]=='1'
    assert even[0][0]>=3*d*(Q(14,15) if low else 1)
    assert e<3*d
    if word==seed5:
        assert orders[19]==6912 and orders[22]==29160 and lines[-1]=='change 41472'
    print('seed',word,d,e,'even/3 >=',Q(even[0][0],3),'odd source',first)

if __name__=='__main__':
    check_seed(seed17,'seed17.txt',17,22032,31104,True)
    check_seed(seed5,'verified.txt',8,270,432,False)
    for q in (Q(14,9),Q(8,5)):
        check_rows(A,False,q)
        check_rows(S,False,q)
        a=18/(8+3*q)
        b=2/a
        assert Q(7,5)<=a<=Q(64,45) and Q(7,5)<=b<=Q(64,45)
    for q in (Q(7,5),Q(64,45)):
        check_rows(B,True,q)
        check_rows(S,True,q)
    print('All weight checks passed.')

# Additional block R = A A C 1. All main checks above are retained.
if __name__=='__main__':
    for left in [126,127]:
        verify(A,True,(left,left+1))
    verify(S,True,(132,133))
    # After the second A, use the sharper 88/90 even bound for S.
    for q in [Q(7,5),Q(64,45)]:
        check_rows(A, True, q)
        incoming=lambda i: [(q if i%2 else Q(14,15))*3**(i//2)]
        orders=[a+3*b*q for a,b in expected[A]]
        assert minima(A,orders,2,incoming)[0][0]>=3*orders[-1]*Q(88,90)
    for q in [Q(132,90),Q(133,90)]:
        check_rows(S,True,q) # even 84/90 suffices for the outgoing rows
    for p in [Q(80,51),Q(8,5)]:
        a=lambda t:18/(8+3*t)
        assert Q(7,5)<=a(p)<=Q(64,45)
        assert Q(132,90)<=a(a(p))<=Q(133,90)
    print('Additional block checks passed.')
