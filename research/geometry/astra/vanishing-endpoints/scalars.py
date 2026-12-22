"""Finite scalar inputs for the wider window, from integer binomials."""
from math import comb
from fractions import Fraction as F

def D(i,k):
    n=3**i
    return F(comb(3*n,k)-3*comb(n,k),3*n)

def check(name,limit,formula,expected):
    for k in range(1,limit+1):
        assert ((formula(k)-expected.get(k,0))/3).denominator==1, (name,k)
    print(name,'inclusive',limit)

check('-D1',9,lambda k:-D(1,k),{4:1,5:1,6:F(-1,3),7:-1,8:-1,9:F(-1,9)})
tables=[
    (13,{9:F(1,3),10:1,11:1,12:F(-5,3),13:-1}),
    (27,{21:1,24:1,27:F(-8,9)}),
    (40,{27:1}),
    (81,{81:F(1,3)}),
    (121,{}),
    (243,{243:1})
]
for i,(limit,expected) in enumerate(tables):
    def neg_delta(k):
        return (D(i,k//3) if k%3==0 else 0)-D(i+2,k)
    check(f'-delta{i}',limit,neg_delta,expected)
