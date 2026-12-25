from itertools import product
for e,b,q in product((1,-1),repeat=3):
 def put(out,i,j,k,v):
    if 2*i+3*j+8*k>24:return
    if j>=2:
        put(out,i,j-2,k+1,v);put(out,i+3,j-2,k,-v)
        put(out,i+2,j-1,k,-e*v);put(out,i+4,j-2,k,-(1+e)*v)
    else:out[i,j,k]=(out.get((i,j,k),0)+v)%3
 class P(dict):
    def __add__(self,b):
        r=P(self)
        for t,v in b.items():put(r,*t,v)
        return r
    def __neg__(self):return P({t:-v for t,v in self.items()})
    def __sub__(self,b):return self+(-b)
    def __mul__(self,b):
        r=P()
        for (i,j,k),v in self.items():
            for (l,m,n),u in b.items():put(r,i+l,j+m,k+n,v*u)
        return r
    def __rmul__(self,b):return P({t:b*v for t,v in self.items()})
    def __pow__(self,n):return self if n==1 else self*(self**(n-1))
 x,y,z=[P({t:1}) for t in [(1,0,0),(0,1,0),(0,0,1)]]
 p=y-b*x**2
 a=x**3-y**2-b*x**2*y+(b-1)*x**4+y**3
 h=p**3+p**4+p**5
 f=a**3-h**2+q*a**2*h-(q+1)*a**4
 terms={t:v for t,v in f.items() if v}
 if b==e and q==-1:
    expected=x**6*y*z+z**3-e*x**8*z
    assert not any((f-expected).values())
 elif e==1 and b==-1 and q==1:
    assert not any((f-z**3-x**8*z).values())
 else:
    assert terms[9,1,0] in (1,2)
    assert all(4*i+6*j+15*k>42 for i,j,k in terms if (i,j,k)!=(9,1,0))
 print(e,b,q,sorted((2*i+3*j+8*k,i,j,k,v) for (i,j,k),v in terms.items()))
