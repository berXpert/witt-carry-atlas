"""Verify the quotient digit and evaluate the first harmonic."""
from ast import literal_eval
from cmath import exp, pi
from math import gcd, isqrt, sin
from sys import argv

if not __debug__:
    raise RuntimeError("assertions required")


def value(m,n,b):
    if b==1:
        return 27*m**8-18*m**4*n**4+24*m*m*n**6-n**8
    return 243*m**8-648*m**6*n**2+54*m**4*n**4-n**8


def test(X,T,b,events):
    assert T**3<=X**8<(T+1)**3
    assert len(set(map(tuple,events)))==len(events)
    for m,n,p,c,d in events:
        assert 13*X<m<=14*X and X<n<=2*X and gcd(m,n)==1 and T<p<=2*T
        assert value(m,n,b)%(p*p)==c*p
        r=m*pow(n,-1,p)%p
        rho=(r-p*(value(r,1,b)//p)*pow(d,-1,p))%(p*p)
        assert value(rho,1,b)%(p*p)==0
        assert (m-n*rho)%p==0 and (m-n*rho)//p*d*pow(n,7,p)%p==c
        assert value(m+p,n,b)%(p*p)==(c+n**7*d)%p*p
    # Compare with direct prime divisibility on the smallest box.
    if X==16:
        primes=[p for p in range(T+1,2*T+1) if all(p%i for i in range(2,isqrt(p)+1))]
        assert sorted((m,n,p) for m,n,p,c,d in events)==[
            (m,n,p) for m in range(13*X+1,14*X+1) for n in range(X+1,2*X+1)
            if gcd(m,n)==1 for p in primes if value(m,n,b)%p==0]
    def total(h,normalized):
        return sum(exp(2j*pi*((c+h*d*(1 if normalized else pow(n,7,p)))%p)/p)
                   for m,n,p,c,d in events)
    H=isqrt(isqrt(T**3))
    assert H**4<=T**3<(H+1)**4
    z=total(0,True)
    def kernel(k,q):
        k=(k+q//2)%q-q//2
        if not k:
            return 1
        return exp(1j*pi*(H-1)*k/q)*sin(pi*H*k/q)/(H*sin(pi*k/q))
    mean=abs(sum(exp(2j*pi*c/p)*kernel(d*pow(n,7,p),p) for m,n,p,c,d in events))
    square=sum(exp(2j*pi*(c/p-a/q))*kernel(d*q-b0*p,p*q)
               for m,n,p,c,d in events for u,v,q,a,b0 in events)
    assert abs(square.imag)<1e-6
    rms=(square.real)**.5
    if X<=32:
        assert abs(mean-abs(sum(total(h,False) for h in range(H))/H))<1e-7
        assert abs(rms-(sum(abs(total(h,True))**2 for h in range(H))/H)**.5)<1e-7
    print(X,T,b,len(events),sum(c==0 for m,n,p,c,d in events),H,
          *(format(x,'.5f') for x in (z.real,z.imag,abs(z)/len(events),mean,rms)))


data=[literal_eval(s) for s in open(argv[1])]
assert [(x,b) for x,t,b,v in data]==[(x,b) for x in (16,32,64,128) for b in (1,2)]
print("X T side events squares H real imag relative ordinary_mean normalized_rms")
for row in data:
    test(*row)
