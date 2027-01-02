"""Real degree-123 replay adapted from Atlas hahn_trace.py and hahn.py."""
from seeds import *
from fractions import Fraction as F
from itertools import product
from functools import cache
import time,os
start=time.time()
def log(*a): print(round(time.time()-start,2),*a,flush=True)
Q=range(3)
basis=list(product(Q,repeat=2))
@cache
def reduceAV(a,v):
 if max(a,v)<3:return [(a,v,0,1)]
 z={}
 if a>=3: terms=[(a-3,v,4,1),(a-2,v,4,-1)]
 else:terms=[(a,v-3,8,-1),(a+1,v-3,8,-1),(a+2,v-3,8,1),(a+1,v-3,10,-1),(a,v-2,8,1)]
 for i,j,k,c in terms:
  for x,y,t,b in reduceAV(i,j):
   key=x,y,t+k
   z[key]=(z.get(key,0)+b*c)%3
 return [(*key,t) for key,t in z.items() if t]
lib=C.CDLL('./conv.so')
lib.conv.argtypes=[I,I,V,V,V]
lib.conv.restype=None
def raw(x,y,r=3):
 n=x.shape[-1]
 z=np.zeros((5,5,2+r,5,n),np.int32)
 x=np.ascontiguousarray(x,dtype=np.int32)
 y=np.ascontiguousarray(y,dtype=np.int32)
 assert x.size==81*n and y.size==27*r*n
 lib.conv(n,r,x.ctypes.data,y.ctypes.data,z.ctypes.data)
 z[:,:,:,0]+=z[:,:,:,3]
 z[:,:,:,1]+=z[:,:,:,3]+z[:,:,:,4]
 z[:,:,:,2]+=z[:,:,:,4]
 w=np.zeros((3,3,r+2,3,n),np.int32)
 for a,v in product(range(5),repeat=2):
  p=z[a,v,:,:3]
  if not p.any():continue
  for i,j,k,c in reduceAV(a,v):
   if k<n:w[i,j,:,:,k:]+=c*p[:,:,:n-k]
 return w%3
class Ring:
 def __init__(self,n,B=None):
  self.n=n
  self.B=B
  self.one=self.term(0)
 def zero(self):return np.zeros((3,3,3,3,self.n),np.int32)
 def term(self,k,a=0,v=0,j=0,d=0):
  x=self.zero();x[a,v,j,d,k]=1;return x
 def low(self,x):
  z=x.any(axis=3)
  return F(min([3*self.n]+[3*int(z[i,j,k].argmax())+4*i+8*j+464*k for i,j,k in product(Q,repeat=3) if z[i,j,k].any()]),6)
 def red(self,z):
  w=z[:,:,:3].copy()
  if z.shape[2]>3 and z[:,:,3:].any():
   assert self.B is not None
   if z.shape[2]>6 and z[:,:,6].any():
    # R^6 = T^464 R² + 2T^232 B R + B². First lower to degrees 4 and 3.
    h=self.zero();h[:,:,0]=z[:,:,6]
    z[:,:,4,...,464:]+=z[:,:,6,...,:-464]
    z[:,:,3]+=raw(h,self.B,1)[:,:,0]
   h=self.zero()
   h[:,:,:2]=z[:,:,3:5]%3
   assert z.shape[2]==5 or not z[:,:,5].any()
   w[:,:,1:,...,464:]+=h[:,:,:2,...,:-464]
   w+=raw(h,self.B,1)
  return w%3
 def mul(self,x,y):
  if x is self.one:return y
  if y is self.one:return x
  return self.red(raw(x,y))
 def cube(self,x):
  n=self.n
  z=np.zeros((3,3,7,3,n),np.int32)
  for a,v in basis:
   p=x[a,v,:,:,: (n+2)//3]
   if not p.any():continue
   t=p.copy()
   t[:,0]+=p[:,1]+p[:,2];t[:,1]+=2*p[:,2]
   for i,j,k,c in reduceAV(3*a,3*v):
    if k<n:z[i,j,::3,:,k::3]+=c*t[:,:,: (n-k+2)//3]
  return self.red(z%3)
 def power(self,x,p):
  if p==0:return self.one
  if p==1:return x
  y=self.power(self.cube(x),p//3)
  for _ in range(p%3):y=self.mul(y,x)
  return y
 def unit(self,x,root=False):
  h=self.low((x-self.one)%3);assert h>0
  q=1
  while q*h<=self.n//2:q*=3
  return self.power(x,(q+1)//2 if root else q-1)
 def evaluate(self,u,terms,base,target=None):
  # All h odd. Horner in (Tz)^2. Derivative computed as z*f',
  # with leading exponent removed separately.
  n=self.n
  z=(self.one+u)%3
  anchor=min(terms); pad=2*(base-anchor)
  assert pad>=0 and all(h%2 for h in terms)
  s=self.mul(z,z)
  width=int((n/4)**.5)+1
  baby=[self.one,s]
  for k in range(2,width+1):
   baby.append(self.cube(baby[k//3]) if k%3==0 else self.mul(baby[-1],s))
  step=4*width
  def comp(der):
   w=self.zero()
   for k in range((n-1)//step,-1,-1):
    m=n-step*k
    if w.any():
     l=m-step
     R=Ring(l,None if self.B is None else self.B[...,:l])
     p=R.mul(w[...,:l],baby[-1][...,:l])
     w.fill(0);w[...,step:m]=p
    for i in range(min(width,(m+3)//4)):
     h=anchor+2*(k*width+i)
     c=terms.get(h,0)*(h if der else 1)%3
     if c:w[...,4*i:m]+=c*baby[i][...,:m-4*i]
    w[...,:m]%=3
   return self.mul(w,self.power(z,anchor-der))
  val=comp(0)
  if target is not None:val=(val-target)%3
  a=comp(1)
  for x in (val,a):
   if pad:
    assert not x[...,:pad].any()
    x[...,:-pad]=x[...,pad:].copy()
    x[...,-pad:]=0
  return val,a

def inputs():
 with open('seeds.json') as fh:W,Y=json.load(fh)
 assert len(W)==1706 and len(Y)==474
 w={F(int(k),243):v for k,v in W.items()}
 y={F(int(k),108):v for k,v in Y.items()}
 first={}
 for r in sorted(w):first.setdefault(r.denominator,r)
 assert first=={1:F(1),3:F(5,3),9:F(19,9),27:F(289,27),81:F(6931,81)}
 assert min(y)==1 and y[1]==2 and y[2]==2 and w[F(6931,81)]==1
 assert all((54*r).denominator==1 for r in y)
 def split(d,cap):
  f,g={},{}
  for r,c in w.items():
   if r>cap:continue
   m=3*d if r.denominator==3*d else d
   h=int(m*r)
   assert h%2 and h==m*r
   (g if m>d else f)[h]=c*(-1)**((h-m)//2)%3
  return f,g,{int(2*d*(r-1)):-c%3 for r,c in y.items() if r<=cap}
 return split(9,15),split(27,123)

def solve(R,data,u,old,cut):
 f,g,y=data
 t=R.zero()
 for k,c in y.items():
  if k<R.n:t[0,0,0,0,k]=c
 for it in range(20):
  v,a=R.evaluate(u,f,19 if old else 289,t)
  h=R.low(v)
  log('residual',R.n,it,h,'certified',min(h,F(R.n,2)-(10 if old else 262)))
  assert h>(2 if old else 116)
  if h>cut:break
  u=(u+R.mul(v,R.unit((-a)%3)) if old else u-R.mul(v,R.unit(a)))%3
 else:raise AssertionError
 return u,a
def forcing(R,data,u,a,old):
 G,b=R.evaluate(u,data[1],289 if old else 6931)
 sign=1 if old else -1
 assert R.low((G-sign*R.one)%3)>0
 L=R.unit(R.mul((-sign*a)%3,R.unit((sign*b)%3)),True)
 h=R.low((R.mul(R.mul(L,L),b)+a)%3)
 log('square residual',h)
 assert h>(116 if old else 3032)
 return R.mul(G,R.cube(L)),L,b
@cache
def half(a,v,k):
 if not a and not v:return int(k==0)
 if 3*k<4*a+8*v or k>=2*a+4*v:return 0
 return sum(c*half(i,j,3*k-t) for i,j,t,c in reduceAV(3*a,3*v))%3
def coeff(x,k):
 return sum(half(a,v,t)*x[a,v,:,k-t] for a,v in basis for t in range(13))%3
def early(data,n):
 R=Ring(n)
 u=(R.term(0,a=1)-R.term(2)+R.term(0,v=1)+R.term(4,d=1))%3
 u,a=solve(R,data,u,True,116)
 S,L,b=forcing(R,data,u,a,True)
 c=coeff(S[:,:,0],232);log('degree 15',c)
 assert not c.any()
 K=R.unit(R.mul(b,R.unit(R.cube((-a)%3))),True)
 assert R.low((R.mul(R.mul(K,R.cube(L)),b)-R.one)%3)>116
 return u,K,S
def resize(x,n):
 z=np.zeros((*x.shape[:-1],n),np.int32)
 k=min(x.shape[-1],n);z[...,:k]=x[...,:k];return z
def main(p):
 assert __debug__ and p>=3296
 data,late=inputs()
 u,K,S=early(data,321 if p==4000 else 401)
 u[:,:,1]=K[:,:,0]
 B=np.pad(S[:,:,0],((0,0),(0,0),(0,0),(464,0)))
 for cut in [240,550,1200,3032]:
  n=2*(p if cut==3032 else cut+265)+1
  R=Ring(n,resize(B,n))
  u,a=solve(R,late,resize(u,n),False,cut)
  np.savez('work%d.npz'%p,u=u,a=a,B=R.B)
 log('starting g')
 P,L,b=forcing(R,late,u,a,False)
 np.savez('result%d.npz'%p,P=P,B=R.B)
 log('W',coeff(P[:,:,2],5600))
if __name__=='__main__':main(int(sys.argv[1]))
