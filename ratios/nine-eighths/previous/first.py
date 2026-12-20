from sympy import symbols, Poly, prod, denom, numer, binomial
x,j,u,v,h=symbols('x j u v h')
def mod3(c):
    assert denom(c)%3!=0, c
    s=int(numer(c))*pow(int(denom(c)),-1,3)%3
    return -1 if s==2 else s
def red(a,cutoff):
    return sum(mod3(c)*prod(z**i for i,z in zip(pw,[x,j,u,v,h]))
        for pw,c in Poly(a,x,j,u,v,h).terms() if sum(i*z for i,z in zip(pw,weights))<cutoff)
def D(r,n):
    return sum((binomial(3**(r+1),k)/3**(r+1)-binomial(3**r,k)/3**r)*x**k for k in range(1,n))
def F(a,b,c):
    return c+a**5-a**7-a**4*b-a**2*b-b**2-a**6
V=j-x**2
X=V+h
for weights,goal in [([3,8,12,24,12],42),([1,3,5,9,4],14)]:
 m=weights[0]
 B=red(u-D(1,8)-V**3/3,8*m)
 J=red(v-D(2,12)+V**3/3-X**3/3,12*m)
 U=red(-D(3,16),16*m)
 T=red(red(F(X,J,U),goal).subs(h,B),goal)
 assert red(J.subs(h,B)+x**6,8*m)==0
 assert red(U-X**6,12*m)==0
 assert red(J.subs(h,B)**3+x**18,24*m)==0
 if m==3:
    assert T== j**5+j**4*x**2+j**3*x**4-j**2*v-j*u*x**6-j*v*x**2-j*x**11-j*x**10+u*x**8-v*x**4+x**13
    for left,right in [(4,4.5),(4.5,5)]:
        for powers,c in Poly(T-u*x**8,x,j,u,v,h).terms():
            diffs=[]
            for n in (left,right):
                W=[3,min(9,2*n),3*n,min(27,6*n),12]
                diffs.append(sum(i*q for i,q in zip(powers,W))-(24+3*n))
            assert min(diffs)>=0 and max(diffs)>0
            if left==4: assert diffs[1]>0
            if right==5: assert diffs[0]>0
 else:
    assert T==u*x**8+x**13-j*x**10+j**3*x**4-v*x**4
 print('Checked with weights',weights,'P =',T)
# Even and odd correction bounds used for all rows in the finite proof.
# Verify the short initial list independently with exact binomials.
from math import comb
from fractions import Fraction as Q
for i in range(1,11):
    K=(4 if i%2 else 2)*3**(i//2)
    for k in range(1,(K if i%2 else K*5//4)+1):
        c=Q(comb(3**(i+1),k),3**(i+1))-Q(comb(3**i,k),3**i)
        if k==K:assert c.denominator==1 and c%3==(-1)**i%3
        else:assert c.numerator%3==0
print('First-block comparisons and correction coefficients passed.')
