"""Exact lift identities and normalized harmonic diagnostics."""
from ast import literal_eval
from cmath import exp, pi
from math import isqrt
from sys import argv

if not __debug__:
    raise RuntimeError("assertions required")


def F(m,n,b):
    if b==1:
        return 27*m**8-18*m**4*n**4+24*m*m*n**6-n**8
    return 243*m**8-648*m**6*n*n+54*m**4*n**4-n**8


def phase(a,p):
    return exp(2j*pi*(a%p)/p)


def trial(X,T,b,events):
    H=isqrt(T)
    rows=[]
    for m,n,p,c,d in events:
        r=m*pow(n,-1,p)%p
        rho=(r-p*(F(r,1,b)//p)*pow(d,-1,p))%(p*p)
        assert F(rho,1,b)%(p*p)==0 and (m-n*rho)%p==0
        g=pow(n,7,p)*d%p
        u=(m-n*rho)//p%p
        assert c==g*u%p==F(m,n,b)//p%p
        for h in (1,2,H):
            assert F(h*m,h*n,b)%(p*p)==p*(pow(h,8,p)*c%p)
            assert ((h*m-h*n*rho)//p)%p==h*u%p
            assert F(h*m+p,h*n,b)%(p*p)==p*((h**8*c+h**7*g)%p)
        # Shift to a square hit outside the sampled box.
        a=m+p*((-c*pow(g,-1,p))%p)
        assert F(a,n,b)%(p*p)==0 and (a-n*rho)%(p*p)==0
        assert F(H*a+p,H*n,b)%(p*p)==p*(pow(H,7,p)*g%p)
        rows.append((p,c,g,u,d,(rho-r)//p))
    N=len(rows)
    A=sum(c==0 for p,c,g,u,*_ in rows)
    def score(h,k,l):
        return sum(phase(h**8*c+k*h**7*g+l*h*u,p) for p,c,g,u,*_ in rows)
    def covariance(i):
        z=[phase(row[1],row[0]) for row in rows]
        w=[phase(row[i],row[0]) for row in rows]
        return abs(sum(a*b.conjugate() for a,b in zip(z,w))/N
                   -sum(z)*sum(w).conjugate()/N**2)
    values=[abs(score(1,0,0))/N,covariance(2),covariance(3),covariance(4),covariance(5)]
    for k,l in [(0,0),(-1,0),(0,-1)]:
        values.append((sum(abs(score(h,k,l)-(0 if k else A))**2
                           for h in range(1,H+1))/H)**.5/N)
    print(X,b,N,A,H,*(format(x,'.6f') for x in values))


data=[literal_eval(s) for s in open(argv[1])]
assert [(x,b) for x,t,b,v in data]==[(x,b) for x in (16,32,64,128) for b in (1,2)]
print('X side events squares H central cov_gradient cov_digit cov_derivative cov_root_digit rms rms_gradient rms_digit')
for row in data:
    trial(*row)
