"""Laurent expansion in x,y,N with I=1/N over F3."""
from collections import Counter
class P(Counter):
 def __mul__(self,b):
    if type(b)==int:b=P({(0,0,0):b})
    out=P()
    for (i,j,k),a in self.items():
        for (l,m,n),c in b.items():
            out[i+l,j+m,k+n]=(out[i+l,j+m,k+n]+a*c)%3
    return P({k:v for k,v in out.items() if v})
 __rmul__=__mul__
 def __add__(self,b):
    if type(b)==int:b=P({(0,0,0):b})
    t=P(self)
    for k,v in b.items(): t[k]=(t[k]+v)%3
    return P({k:v for k,v in t.items() if v})
 def __sub__(self,b):return self+b*(-1)
 def __pow__(self,n):
    if n==0:return P({(0,0,0):1})
    if n%3==0:return P({tuple(3*z for z in k):v for k,v in (self**(n//3)).items()})
    return (self**(n-1))*self
x,y,N,I=[P({k:1}) for k in [(1,0,0),(0,1,0),(0,0,1),(0,0,-1)]]
A,B=x,y
U=B+A**2
G=A**4*(-1)-U**2
x=A**3+N*G+N**2*A**5
y=U**3+N**2*U**4
z=(y-x**2)*I
F=y*(y-x**2)
C=z**9*I**3-x**3*z**3-x**3*I**3-F
J=(y+x**2)*C*(-1)+1
T=x*(C*y-1)*I
V=T*(A*(A**2+U)+N*A**4)*(-1)-J*U**3*A

def low(poly,weight,end):
    result=P()
    for (e,f,c),v in poly.items():
        h=f*weight+1458*c
        if h<=end:
            # A^18-1 has order >=4374, A^54-1 has order >=13122.
            assert h+13122>end
            result=result+P({(e%(54 if h+4374<=end else 18),f,c):v})
    return result

residual=(A**12-A**10*B-A**13*N)*B**27*I**13 + (A**18-A**16*B)*B**3*I-A**3*B**2
assert low(V,702,1706)==low(residual,702,1706)
S=z**3-x**3*(y**2+N**2*z**2)
delayed=B**9*I**3-A**15*B**3+N*(A**16*B**3+A**14*B**4-A**12*B**5)+N**2*(A*B**2-A**3*B)
assert low(S,486,4050)==low(delayed,486,4050)
print("Laurent checks passed")
