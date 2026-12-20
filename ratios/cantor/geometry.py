"""Run with Python 3.9+, no third-party dependencies. Keep assertions enabled."""
from blocks import A,B,C,S,T,degree,minima,seed17,seed5
from fractions import Fraction as Q
from itertools import product
from math import comb
from collections import Counter
from decimal import Decimal as D, getcontext
from pathlib import Path
import csv
getcontext().prec=60
x,y=Q(80,51),Q(8,5)
s=lambda p:(8+p)/6
t=lambda p:Q(40,27)+p/18
a=lambda p:18/(8+3*p)
r=lambda p:s(a(a(p)))
R=A+A+S
blocks={'T':T,'S':S,'R':R}
funcs={'T':t,'S':s,'R':r}
L,U=t(y),s(x)
assert x==t(x)<L<r(x)<r(y)<U<s(y)==y
assert L==Q(212,135) and U==Q(244,153) and U-L==Q(56,2295)
assert (r(x),r(y))==(Q(232,147),Q(1852,1173))
print('Endpoints',x,L,r(x),r(y),U,y)
seeds={x:(seed17+S,4758912,7464960),y:(seed5,270,432)}
for part in Path('examples.txt').read_text().split('word ')[1:]:
    w,*lines=part.splitlines()
    d,e=map(int,lines[-1].split()[1:])
    orders=[int(l.split()[1]) for l in lines[:-1]]
    assert orders[len(w)]==d
    odd,even=(minima(w,orders,i,lambda h:[degree(b,h) for b in '01']) for i in [1,2])
    assert odd[0][0]==e<odd[1][0] and odd[0][1]>=0 and w[odd[0][1]] in '12'
    assert even[0][0]>=3*d and e<2*d
    seeds[Q(e,d)]=(w,d,e)
inner=sorted(set(seeds)-{x,y})
assert len(inner)==4 and L<inner[0]<r(x)<r(y)<inner[1]<inner[2]<inner[3]<U
print('Other exact examples', *inner)
def apply(h,p):
    for b in h[::-1]:p=funcs[b](p)
    return p
def example(h,p):
    w,d,e=seeds[p]
    for b in h[::-1]:
        q=Q(e,d)
        if b!='S':
            d,e=16*d+6*e,36*d
            if b=='T': d,e=3*e,6*d
            else: d,e=16*d+6*e,36*d
        d,e=216*d,288*d+36*e
        w+=blocks[b]
        assert Q(e,d)==funcs[b](q)
    assert Q(e,d)==apply(h,p)
    return w,d,e
def dec(x):return D(x.numerator)/D(x.denominator)
def root(ratios):
    ratios=list(map(dec,ratios))
    lo,hi=D(0),D(1)
    for _ in range(160):
        m=(lo+hi)/2
        if sum(r**m for r in ratios)>1:lo=m
        else:hi=m
    return (lo+hi)/2
two=[Q(1,18),Q(1,6)]
deriv=lambda p:486/(118+24*p)**2
print('Two maps', root(two))
print('Three maps, lower and upper roots',root(two+[deriv(y)]),root(two+[deriv(x)]))
# Exact integer certificates for the two bounds on the larger subsystem.
# Decimal estimates only suggest candidate rational summands.
def certify(ratios, test, above):
    m,n=test.numerator,test.denominator
    M=10**7
    estimates=[int(M*dec(v)**dec(test))+(0 if above else 1) for v in ratios]
    for u,v in zip(estimates,ratios):
        lhs,rhs=u**n*v.denominator**m, M**n*v.numerator**m
        assert lhs<rhs if above else lhs>rhs
    assert sum(estimates)>M if above else sum(estimates)<M
    print(test,'bounds in ten millionths',estimates,'sum',sum(estimates))
certify(two+[deriv(y)],Q(40449,100000),True)
certify(two+[deriv(x)],Q(40482,100000),False)
with open('gaps.csv','w',newline='') as out:
    wr=csv.writer(out)
    wr.writerow(['round','address_outer_first','left','right','width','ratio_inside','partner','d','e','word_low_to_high'])
    for n in range(10):
        sizes=Counter()
        for address in product('TS',repeat=n):
            h=''.join(address)
            l,u=apply(h,L),apply(h,U)
            size=u-l
            sizes[size]+=1
            assert size==(U-L)/18**h.count('T')/6**h.count('S')
            w,d,e=example(h,Q(27,17))
            assert l<Q(e,d)<u
            wr.writerow([n+1,h or 'root',l,u,size,Q(e,d),Q(3*d,e),d,e,w])
        assert len(sizes)==n+1
        for j in range(n+1):
            assert sizes[(U-L)/18**j/6**(n-j)]==comb(n,j)
        assert sum(f*k for f,k in sizes.items())==(U-L)*Q(2,9)**n
with open('ratios.csv','w',newline='') as out:
    wr=csv.writer(out)
    wr.writerow(['address_outer_first','seed','ratio','partner','d','e','word_low_to_high'])
    for n in range(6):
        for address in product('TRS',repeat=n):
            h=''.join(address)
            for p in sorted(seeds):
                w,d,e=example(h,p)
                wr.writerow([h or 'root',p,Q(e,d),Q(3*d,e),d,e,w])
print('All geometry checks passed.')
