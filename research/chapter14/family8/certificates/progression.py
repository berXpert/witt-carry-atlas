"""Direct progression for arbitrarily chosen k. Search returns probable primes only."""
from math import gcd
from sys import argv
def octics(m,n):
    A=27*m**8-18*m**4*n**4+24*m**2*n**6-n**8
    B=243*m**8-648*m**6*n**2+54*m**4*n**4-n**8
    return A,B
def family(k):
    n=1; L=3
    for _ in range(k):
        n+=L*((-(n**8+11)//L*pow(8*n**7,-1,3))%3)
        L*=3
    while gcd(n,2*11*23)>1:n+=L
    assert (n**8+11)%L==0
    step=2*3**((k+1)//2)
    m=0
    for p,y in ((11,4),(23,5)):
        m+=step*((y*n-m)*pow(step,-1,p)%p)
        step*=p
    m+=step*((6*n-m+step-1)//step)
    assert m>=6*n and m%6==0 and (m-4*n)%11==(m-5*n)%23==0
    return m,step,n,L
def candidates(k,limit):
    from sympy import isprime
    m0,d,n,L=family(k)
    for j in range(limit):
        m=m0+d*j
        if gcd(m,n)!=1:continue
        A,B=octics(m,n)
        p,q=A//11,B//23
        assert A==11*p and B==23*q and (p-1)%L==0
        if isprime(p) and isprime(q):
            yield j,m,n,p,q
if __name__=='__main__':
    k,limit=map(int,argv[1:])
    for j,m,n,p,q in candidates(k,limit):
        print(m,n,p,q,flush=True)
