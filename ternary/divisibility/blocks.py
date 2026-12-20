"""Check the block identities using integer-weighted truncation. Requires SymPy."""
from sympy import symbols, Poly, prod, denom, numer, binomial
x,j,u,v,h=symbols('x j u v h')
def cut(a,n):
    p=Poly(a,x,j,u,v,h)
    return sum(c*prod(z**i for i,z in zip(pw,[x,j,u,v,h]))
      for pw,c in p.terms() if sum(i*z for i,z in zip(pw,[1,3,6,9,4]))<n)
def mod3(c):
    assert denom(c)%3!=0, c
    s=int(numer(c))*pow(int(denom(c)),-1,3)%3
    return -1 if s==2 else s
def red(a,n):
    p=Poly(cut(a,n),x,j,u,v,h)
    return sum(mod3(c)*prod(z**i for i,z in zip(pw,[x,j,u,v,h])) for pw,c in p.terms())
def D(r,n):
    return sum((binomial(3**(r+1),k)/3**(r+1)-binomial(3**r,k)/3**r)*x**k for k in range(1,n))
def F(a,b,c):
    return c+a**5-a**7-a**4*b-a**2*b-b**2-a**6
V=j-x**2
X=V+h
B=red(u-D(1,8)-V**3/3,8)
assert red(B-V**2-D(2,8)-F(x,j,u),8)==0
J=red(v-D(2,12)+V**3/3-X**3/3,12)
U=red(-D(3,16),16)
assert U==x**12+x**15 and red(-D(4,24),24)==-x**18
assert red(J.subs(h,B)+x**6,8)==0
assert red(U-X**6,14)==0
assert red(U-V**6,16).subs(j,x**3).expand()==0
assert red(U-V**6,16)==x**15-j**3*x**6
T=red(red(F(X,J,U),16).subs(h,B),16)
assert red(T,13)==0
assert red(T,14)==x**13-v*x**4-j*x**10+j**3*x**4
delta=j-x**3
error=delta**2*x**8-delta*x**6*(u-x**6)+x**9*(x**6-j**2)
assert red(T.subs(v,j**3)-(x**8-x**9)*F(x,j,u)-error,16)==0
print('All weighted identities verified.')
# Verify the bounds used at the end of the suffix.
def first(n):
    for i in range(1,3**(n+1)+1):
        c=(binomial(3**(n+1),i)/3**(n+1)-binomial(3**n,i)/3**n)
        if numer(c)%3: return i
assert [first(n) for n in range(1,8)]==[4,6,12,18,36,54,108]
assert red(D(2,8)-x**6,8)==0
print('Low-index difference orders verified.')
# Use exact fractional weights at the two smaller ratios.
from fractions import Fraction as Rat
for wt in [Rat(9,2),Rat(27,5)]:
    def cut(a,n):
        p=Poly(a,x,j,u,v,h)
        return sum(c*prod(z**i for i,z in zip(pw,[x,j,u,v,h]))
          for pw,c in p.terms() if sum(i*z for i,z in zip(pw,[1,3,wt,9,4]))<n)
    B=red(u-D(1,8)-V**3/3,8)
    T=red(red(F(X,J,U),16).subs(h,B),16)
    assert red(T,8+wt+Rat(1,10))==(u*x**8 if wt==Rat(9,2) else j**3*x**4-j*x**10+u*x**8-v*x**4+x**13)
print('Both lower-weight expansions verified.')
