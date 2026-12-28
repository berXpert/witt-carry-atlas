"""Finite packet, energy and distinct-value correlation controls."""
from collections import Counter
from cmath import exp, pi
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("assertions required")


def octic(m,n,b):
    if b:
        return 243*m**8-648*m**6*n**2+54*m**4*n**4-n**8
    return 27*m**8-18*m**4*n**4+24*m*m*n**6-n**8


def primes(t):
    return [p for p in range(t+1,2*t+1)
            if all(p%j for j in range(2,isqrt(p)+1))]


def check(vals,t,direct=False):
    events = [(n,p,(n//p)%p) for p in primes(t) for n in vals if n%p==0]
    terms = Counter((p,c) for n,p,c in events)
    counts = Counter((p,n) for n,p,c in events)
    energy = sum(v*v for v in terms.values())
    diag = sum(v*v for v in counts.values())
    hits = sum(c==0 for n,p,c in events)
    if direct:
        total = square = 0
        for p in primes(t):
            z = [exp(2j*pi*r/(p*p)) for r in range(p*p)]
            for j in range(p):
                v = sum(z[((j+k*p)*n)%(p*p)] for k in range(p) for n in vals)/p
                w = sum(z[(j*c*p)%(p*p)] for n,q,c in events if q==p)
                assert abs(v-w)<1e-9
                total += v/p
                square += abs(v)**2/p
        assert abs(total-hits)<1e-9 and abs(square-energy)<1e-9
        off = sum(p==q and c==d and n!=m
                  for n,p,c in events for m,q,d in events)
        assert energy-diag == off
    J = 16
    phases = [exp(2j*pi*c/p) for n,p,c in events]
    upper = sum(abs(sum(z**j for j in range(J)))**2 for z in phases)/J**2
    sums = [sum(z**j for z in phases) for j in range(J)]
    assert abs(upper-(len(events)+2*sum((1-j/J)*sums[j].real
                                          for j in range(1,J)))/J)<1e-8
    pair = sum((J-abs(j))*abs(sums[abs(j)])**2 for j in range(1-J,J))/J**2
    cross = sum(abs(sum((z*w.conjugate())**j for j in range(J)))**2
                for (n,p,c),z in zip(events,phases)
                for (m,q,d),w in zip(events,phases) if n!=m and p!=q)/J**2
    omitted = sum(n==m or p==q for n,p,c in events for m,q,d in events)
    assert hits<=upper+1e-8 and hits**2<=pair+1e-8
    assert -1e-8<=pair-cross<=omitted+1e-8
    print(t,len(vals),len(events),hits,diag,energy,format(upper,'.5f'),format(cross,'.5f'))


print("T inputs events hits diagonal energy Fejer distinct_cross")
check([53**2*28+c for c in (0,0,1,53,53**2)]+[47**2*31],42,True)
for x in (8,16,32):
    t = round(x**(8/3))
    for side in (0,1):
        check([octic(m,n,side) for m in range(13*x+1,14*x+1)
               for n in range(x+1,2*x+1) if gcd(m,n)==1],t)
