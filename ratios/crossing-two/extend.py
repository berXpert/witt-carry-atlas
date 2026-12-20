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
for weights,goal in [([20,56,84,168,80],246),([20,60,90,180,80],260)]:
 B=red(u-D(1,8)-V**3/3,160)
 J=red(v-D(2,12)+V**3/3-X**3/3,240)
 U=red(-D(3,16),320)
 T=red(red(F(X,J,U),goal).subs(h,B),goal)
 print('B',B,'J',J,'T',T)
 assert red(J.subs(h,B)+x**6,160)==0
 assert T == u*x**8
 assert red(U-X**6,252)==0
 assert red(J.subs(h,B)**3+x**18,480)==0
 assert red(-D(4,24)+x**18,480)==0
print("Both block identities passed.")
# B1, powers measured in twentieths for j > 8/3.
weights=[20,53,80,160,80]
assert red(-D(3,14)-D(2,8).subs(x,V),270)==0
print('B1 identity passed.')
