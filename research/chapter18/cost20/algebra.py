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
X,Y=x,y
def cut(poly,end):
    return P({k:v for k,v in poly.items() if k[1]*720+k[2]*1458<=end})
U=Y-X**2
G=X**4+U**2
A=X**3+N*G+N**2*X**5
B=U**3-N**2*U**4
H=B-A**2
x=A**3+N**3*(A**4-H**2)
y=H**3
z=cut((y-x**2)*I**3,3000)
assert all(b*720+c*1458>=0 for a,b,c in z)
C=cut(z**9*I**9-x**3*z**3-x**3*I**9-y*(y-x**2),7800)
T=cut(x*cut(C*y-1,7800)*I**3,3200)
L=cut(A*cut(T*B-1,3200)*I,1706)
J=cut(T*H-1,1706)
V=cut(L*(X*(X**2-U)-N*X**4)-J*U**3*X,1706)
def low(poly,weight,end):
    result=P()
    for (e,f,c),v in poly.items():
        h=f*weight+1458*c
        if h<=end:
            for mod in (6,18,54,162,486):
                if h+243*mod>end:break
            assert h+243*mod>end
            key=(e%mod,f,c)
            result[key]=(result[key]+v)%3
    return P({k:v for k,v in result.items()if v})
claimed=(X**3+X*Y)*Y**81*I**40-(X**4*Y+1)*Y**27*I**13+(X**4*Y+1)*Y**3*I-X**3*Y**2+X**4*Y**81*I**39
assert low(V,720,1706)==low(claimed,720,1706)
print("weighted identity passed")
