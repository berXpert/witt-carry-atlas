"""Weighted identities for the 1222 ending. Run with assertions enabled."""
from identities import V, B, D, F, x, j, u, v, h, red
from math import comb
from fractions import Fraction as Q
def neg(i,N,y):
    # L_i(-1,z)=-L_i(1,-z)
    return -D(i,N).subs(x,-y)
# After the first 1, B is the zero change through weights below 8.
W=red(B+V**2,8)
R=red(v-D(2,12)-neg(1,6,V)+W**2,12)
T=red(-D(3,18)-neg(2,9,V)-neg(1,5,W)+R**2,18)
assert red(W,5)==-x**4
assert red(R,7)==-x**6
# h now denotes the order >=4 remainder j-x^3.
res=red((T-(x**10+x**11)*F(x,j,u)).subs(v,j**3).subs(j,x**3+h),18)
assert res==0
print('1222 leading expression verified through weights below 18.')
# Supplementary checks for the first few scalar corrections through
# the full 4/3 factor for even rows (upper endpoint excluded).
for i in range(1,11):
    k0=(2 if i%2==0 else 4)*3**(i//2)
    stop=k0*4//3 if i%2==0 else k0+1
    for k in range(1,stop):
        c=Q(comb(3**(i+1),k),3**(i+1))-Q(comb(3**i,k),3**i)
        if k==k0:assert c.denominator==1 and c%3==(-1)**i%3
        else:assert c.numerator%3==0
# Linear bounds in L=lambda/M. Strict inequalities inside (16,18)
# may be equalities at one endpoint.
for a,b in [(lambda l:108,lambda l:162-4*l),
            (lambda l:324,lambda l:8*l+162),
            (lambda l:12*l,lambda l:18*l-108),
            (lambda l:36*l,lambda l:216+18*l),
            (lambda l:3*(2*l+36),lambda l:18*l-108),
            (lambda l:9*(2*l+36),lambda l:216+18*l)]:
    diffs=[a(l)-b(l) for l in [16,18]]
    assert min(diffs)>=0 and max(diffs)>0
print('Scalar checks and output precision comparisons passed.')
