"""Bernardi series and block factorials. No analytic inputs."""
from fractions import Fraction as Q
from math import comb, isqrt
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from heights.bernardi import A, P_POINT, Q_POINT, add



def unit_product(n,k):
    """Product excluding multiples of 3. Blocks of length B with B^3=0."""
    m=3**k
    B=3**((k+2)//3)
    q,r=divmod(n,B)
    a,b,c=1,0,0
    partial=1
    for i in range(1,B):
        if i%3:
            a,b,c=a*i%m,(b*i+a)%m,(c*i+b)%m
            if i<=r:
                partial=partial*(q*B+i)%m
    b=b*pow(a,-1,m)%m
    c=c*pow(a,-1,m)%m
    s=q*(q-1)//2
    t=q*(q-1)*(2*q-1)//6
    return pow(a,q,m)*(1+B*b*s+B**2*(c*t+b*b*((s*s-t)//2)))*partial%m


def frobenius(j,k):
    u=(9**j-1)//4
    v=3*u+1
    m=3**k
    return pow(289,u-v,m)*unit_product(v,k)**2*pow(unit_product(2*v,k),-1,m)%m


def residue(q,M):
    return q.numerator*pow(q.denominator,-1,M)%M


def log3(q,L):
    M=3**L
    x=residue(q,M)
    assert x%3
    z=(x if x%3==1 else -x)-1
    return residue(sum(Q((-1)**(i-1)*z**i,i) for i in range(1,2*L+1)),M)


def evaluate(U,m,L):
    M=3**L
    X=U
    for _ in range(m.bit_length()-1):
        X=add(X,X)
    x,y=X
    e=isqrt(x.denominator)
    assert x.denominator==e**2 and y.denominator==e**3 and e%3==0
    for p in (2,17):
        assert e%p==0 or x.numerator%p or y.numerator%p
    t=-x/y
    w=[comb(2*j,j)*A**j for j in range((L+1)//2+1)]
    zeta=[1]+[Q(-w[j],2*(4*j-1)) for j in range(1,len(w))]
    z=sum(u*t**(4*j+1)/(4*j+1) for j,u in enumerate(w))
    S=sum(t**(4*j)/(4*j)*sum(zeta[i]*w[j-i] for i in range(j+1)) for j in range(1,len(w)))
    return residue(z/m,M),residue(Q(2,m*m)*(log3(e/t,L)-S),M)


def regulator(k=27):
    if k<1:
        raise ValueError("need positive precision")
    MOD=3**k
    L=max(10,k)+4
    M=3**L
    for n in (1,57,1089,12415):
        a=1
        for j in range(1,n+1):
            if j%3: a=a*j%3**11
        assert a==unit_product(n,11)
    c=frobenius(k//2,k)
    assert c==frobenius(k//2+1,k)
    points=[P_POINT,Q_POINT,add(P_POINT,Q_POINT),add(P_POINT,(Q_POINT[0],-Q_POINT[1]))]
    rows=[evaluate(U,4,L) for U in points]
    assert rows==[evaluate(U,2,L) for U in points]
    (z,a),(t,d),(p,f),(q,g)=rows
    assert (z+t-p)%M==(z-t-q)%M==(f+g-2*(a+d))%M==0
    b=(f-a-d)*pow(2,-1,M)%M
    V=(a*d-b*b)%M
    W=(2*b*z*t-d*z*z-a*t*t)%M
    assert V%9==W%27==0
    x=V//9
    y=(W//27)*pow(c,-1,MOD)%MOD
    lam=pow(log3(Q(4),L)//3,-2,MOD)
    return (2*x+6*y)*lam%MOD,(2*x-2*y)*lam%MOD


if __name__=="__main__":
    print(regulator())
