"""Optional independent expansion check in SymPy over F3."""
from sympy import symbols, Poly

a,e,r=symbols("A E R")
for b in (-1,1):
    B=e-b*a**2
    x=a+B
    y=a**3+r-a*B*x
    repeat=B**3-x**2*(y-x**3)-b*y**2-x**7-b*x**8+b*x**2*y**2-x**4*y
    claim=a**4*e+e**3-b*a**5*e-a**2*(r+a**5)
    for (i,j,k),c in Poly(repeat-claim,a,e,r,modulus=3).terms():
        # m/d in (2,4), ord(R)/d >= min(5,2+m/d), strictly >4.
        # At endpoints 2,3,4 the lower bound is piecewise linear.
        margins=[i+j*t+k*min(5,2+t)-4-t for t in (2,3,4)]
        assert min(margins)>=0 and margins[1]>0
    for (i,j,k),c in Poly(b*x**10+x**11-b*a**10-b*a**9*e,a,e,r,modulus=3).terms():
        assert i+2*j>=12
    print('verified sign',b)
