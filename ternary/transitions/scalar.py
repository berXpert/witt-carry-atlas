"""Finite binomial coefficient comparisons used by the higher row lemma."""
from fractions import Fraction
from math import comb

def F(b,j,l):
    q=3**j
    return Fraction(comb(q,l)*b**(q-l),q) if 1<=l<=q else Fraction(0)

def f(b,j,l):
    return F(b,j+1,l)-F(b,j,l)

for b in [1,-1]:
    for j,n in enumerate([9,21,27]):
        for l in range(1,n+1):
            a=f(b,j+2,l)-(f(b,j,l//3) if l%3==0 else 0)
            assert (a.numerator%3!=0)==(l==n),(b,j,l,a)
        print('b',b,'j',j,'first difference',n)
