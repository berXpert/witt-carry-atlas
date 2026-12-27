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
H=y-x**2
F=x**4+H**2
D=x**3+N*F+N**2*x**5
R=H**3-N**2*H**4
L=R-D**2
S=R+D**2
T=S**3*I**3-D**3*S*R
C=(-1)*D*(T*D**3*R+1)
K=(-1)*(T*D**3*L+1)
V=(C*I)*(x*(x**2-H)-N*x**4)-K*H**3*x
def low(poly):
    return {k:v for k,v in poly.items() if 702*k[1]+1458*k[2]<=1706}

reduced=(x**36+x**34*y)*y**3*I-(x**21+x**19*y)*y**9*I**4-x**3*y**2
error=(x**36*(-1)+1)*(x**4*y*I+x**6*I-x**7)
if low(V)!=low(reduced+error):
    raise ValueError("coefficient identity failed")
print("verified",len(low(V)),"terms")
