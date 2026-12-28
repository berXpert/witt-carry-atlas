"""Standalone witness verifier. Python 3.9+, no libraries or network required."""
import json
from math import gcd,isqrt
from pathlib import Path

def require(ok):
    if not ok: raise ValueError("Invalid witness")

def plus(P,Q,a,N):
    if P is None: return Q
    if Q is None: return P
    x,y=P
    u,v=Q
    if x==u:
        if (y+v)%N==0: return None
        require(y==v)
        num,den=3*x*x+a,2*y
    else:
        num,den=v-y,u-x
    require(gcd(den,N)==1)
    slope=(num*pow(den,-1,N))%N
    X=(slope**2-x-u)%N
    return X,(slope*(x-X)-y)%N

def prime(N,chain):
    for value,a,x,y,r in chain:
        require(N==value and 3<r<N and r*r>16*N and gcd(6,N)==1)
        require(all(0<=v<N for v in (a,x,y)))
        b=(y*y-x**3-a*x)%N
        require(gcd(4*a**3+27*b**2,N)==1)
        # Independent right-to-left scalar multiplication. Every division
        # must remain legal modulo every prime divisor of N.
        T=(x,y)
        S=None
        t=r
        while t:
            if t%2: S=plus(S,T,a,N)
            t//=2
            if t:T=plus(T,T,a,N)
        require(S is None)
        N=r
    require(1<N<2**32 and all(N%j for j in range(2,isqrt(N)+1)))

def weight(p):
    t=p*p-1
    require(t>0 and t%3==0)
    t//=3
    h=1
    while t%3==0:
        t//=3
        h*=3
    return h

def verify(path):
    k=int(path.stem[1:])
    m,n,C,D=json.loads(path.read_text())
    require(0<6*n<=m and gcd(m,n)==1 and m%6==0)
    require(gcd(n,253)==1 and (m-4*n)%11==0 and (m-5*n)%23==0)
    # Homogeneous octics in Horner form, independent of the search.
    u,v=m*m,n*n
    A=((27*u*u-18*v*v)*u+24*v**3)*u-v**4
    B=((243*u-648*v)*u+54*v*v)*u*u-v**4
    p,q=A//11,B//23
    require(11*p==A and 23*q==B and len({11,23,p,q})==4)
    prime(p,C)
    prime(q,D)
    require((p-1)%3**(k+1)==0)
    H=sum(map(weight,(11,23,p,q)))
    require(H>=3**k)
    print(f"{path.stem}  s={m}/{n}  H={H}  weights={list(map(weight,(11,23,p,q)))}  prime steps={len(C)+len(D)}")
    return (m,n,p,q,H)
if __name__=="__main__":
    paths=sorted(Path(__file__).parent.glob('[af][0-9][0-9].json'))
    require(bool(paths))
    for path in paths: verify(path)
