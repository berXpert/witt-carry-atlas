"""Exact finite Hahn transport and degree-123 trace checks for Witt Carry Atlas.

Run with NumPy, libgmp, and the existing hahn.py. With no seed file, replay
the centered integer ghosts (independently checked against centered_audit.cpp).
This file does not use floating-point arithmetic or assert a Lean theorem.
"""
import ctypes as C
import numpy as np
import sys
import json
G=C.CDLL("libgmp.so.10")
class M(C.Structure):
 _fields_=[("alloc",C.c_int),("size",C.c_int),("d",C.c_void_p)]
def call(n,types):
 f=getattr(G,"__gmpz_"+n); f.argtypes=types; f.restype=None; return f
P=C.POINTER(M); S=C.c_size_t; I=C.c_int; V=C.c_void_p
init=call("init",[P]); clear=call("clear",[P]); imp=call("import",[P,S,I,S,I,S,V])
mul=call("mul",[P,P,P]); tr=call("fdiv_r_2exp",[P,P,C.c_ulong]); exp=call("export",[V,C.POINTER(S),I,S,I,S,P])
nu=np.uint64
def gconv(a,b,n,mod):
 aa=np.flatnonzero(a[:n]); bb=np.flatnonzero(b[:n]); out=np.zeros(n,dtype=nu)
 if not len(aa) or not len(bb): return out
 i,j=int(aa[0]),int(bb[0]); length=n-i-j
 if length<=0: return out
 la=min(len(a)-i,length); lb=min(len(b)-j,length)
 bound=min(la,lb)*(mod-1)**2
 z=max(1,(bound.bit_length()+15)//16)
 def pack(v,l):
  w=np.zeros((l,z),dtype="<u2")
  for k in range(min(4,z)): w[:,k]=(v[:l]>>16*k)
  return w
 x,y=M(),M();init(x);init(y)
 w1=pack(a[i:],la); w2=pack(b[j:],lb)
 imp(x,la,-1,2*z,-1,0,w1.ctypes.data);imp(y,lb,-1,2*z,-1,0,w2.ctypes.data)
 mul(x,x,y);tr(x,x,16*z*length)
 w=np.zeros((length,z),dtype="<u2"); size=S()
 exp(w.ctypes.data,C.byref(size),-1,2*z,-1,0,x);clear(x);clear(y)
 if z<=3:
  row=w[:,z-1].astype(nu)
  for k in range(z-2,-1,-1): row=(row<<16)+w[:,k]
  out[i+j:]=row%mod
 else:
  row=w[:,z-1].astype(nu)
  for k in range(z-2,-1,-1): row=((row<<16)+w[:,k])%mod
  out[i+j:]=row%mod
 return out
def center(w,cap):
 w+="00"; n=cap//2+1
 p=[3**j for j in range(len(w)+2)]
 powers=[]; cs=1
 for ix,d in enumerate(w,1):
  q=p[ix]; mod=3*q; cnt=min(n,(q+1)//2)
  cs+=(-1 if d=="2" else int(d))*q
  rhs=np.zeros(cnt,dtype=nu);rhs[0]=(2+cs)%mod
  val=0; unit=1
  for k in range(1,min(q,2*(cnt-1))+1):
   a,b=q-k+1,k
   while a%3==0: a//=3;val+=1
   while b%3==0: b//=3;val-=1
   unit=unit*a*pow(b,-1,mod)%mod
   if k%2==0: rhs[k//2]=2*unit*p[val]%mod
  for j,prev in enumerate(powers,1):
   mm=p[ix-j+1]
   left=np.flatnonzero(prev)
   if len(left) and 3*left[0]<cnt:
    powers[j-1]=gconv(gconv(prev,prev,cnt,mm),prev,cnt,mm)
    rhs+=mod-p[j]*powers[j-1]
   else:
    powers[j-1]=np.zeros(0,dtype=nu)
  assert not np.any(rhs%q)
  if ix==len(w)-1: A=rhs//q%3
  powers.append(rhs//q%3)
  if cap>100000: print(f"row {ix}/{len(w)}",file=sys.stderr,flush=True)
 A=np.pad(A,(0,n-len(A)))
 last=np.pad(powers[-1],(0,n-len(powers[-1])))
 b=(last+3-A)%3
 b[::3]=(b[::3]+3-A[:(n+2)//3])%3
 return b
def seed(w,base,unit,sign,capq,jj=3):
 b=center(w,base+capq*unit)
 f={int(2*i-base):int(b[i]) for i in np.flatnonzero(b)}
 assert min(f)==unit
 for _ in range(jj):
  out={}
  for k in sorted({x*d for x in f for d in (1,3,9,27,81) if x*d<=capq*unit}):
   c=(f.get(k,0)-sign*(out.get(k//3,0) if k%3==0 else 0)-(out.get(k//9,0) if k%9==0 else 0))%3
   if c:out[k]=c
  f=out
 return f

import hahn as h15

# The second section expects hahn.py functions loaded into module h15.
import numpy as np, json, sys
from fractions import Fraction
from functools import cache
from itertools import product
B=tuple(product(range(3),repeat=3))
BI={v:k for k,v in enumerate(B)}

def paired(a,b,n):
 # Exact multivariate Kronecker: (a,v,j) base 5, T half-grid
 # with stride 2n-1; coefficients need <=24-bit slots.
 stride=2*n-1; rows=125
 assert 4*27*n < (1<<24)
 def to_pack(x,channel):
  buf=np.zeros((63,stride,3),dtype=np.uint8)
  for i,(a,b,c) in enumerate(B):
   key=a+5*b+25*c
   buf[key,:n,0]=x[i,channel] if channel<2 else (x[i,0]+x[i,1])%3
  return buf
 def mon(a,b):
  out=np.zeros((rows,stride,3),dtype=np.uint8)
  x,y=M(),M();init(x);init(y)
  imp(x,63*stride,-1,3,-1,0,a.ctypes.data)
  imp(y,63*stride,-1,3,-1,0,b.ctypes.data)
  mul(x,x,y); size=S()
  exp(out.ctypes.data,C.byref(size),-1,3,-1,0,x);clear(x);clear(y)
  return out[:,:n].sum(axis=2,dtype=np.int32)%3
 rr=mon(to_pack(a,0),to_pack(b,0))
 ii=mon(to_pack(a,1),to_pack(b,1))
 cr=mon(to_pack(a,2),to_pack(b,2))
 vals={}
 for i in range(rows):
  p=np.stack([(rr[i]-ii[i])%3,(cr[i]-rr[i]-ii[i])%3])
  if p.any():vals[i%5,(i//5)%5,i//25]=p
 return vals

class Ring:
 def __init__(self,n,relation_shift=464):
  self.n=n
  self.one=self.term(0)
  self.rrel=None
  self.gamm=relation_shift
 def zero(self):return np.zeros((27,2,self.n),dtype=np.int32)
 def term(self,k,a=0,v=0,j=0,re=1,im=0):
  x=self.zero(); x[BI[a,v,j],:,k]=[re%3,im%3];return x
 def shift(self,x,k):
  out=self.zero()
  if k>=0:
   if k<self.n:out[:,:,k:]=x[:,:,:self.n-k]
  else:
   assert not x[:,:,:-k].any(), ("uncancelled negative Laurent shift",k,self.low(x))
   out[:,:,:self.n+k]=x[:,:,-k:]
  return out
 def low(self,x):
  ans=3*self.n
  for i,(a,v,j) in enumerate(B):
   k=np.flatnonzero(x[i].any(axis=0))
   if len(k):ans=min(ans,3*int(k[0])+4*a+8*v+self.gamm*j)
  return Fraction(ans,6)
 def unpack(self,a):
  return [(B[int(k)],a[k]) for k in np.flatnonzero(a.any(axis=(1,2)))]
 def convolve(self,a,b):
  def con(x,y):
   return gconv(x.astype(nu),y.astype(nu),self.n,3).astype(np.int32)
  r,s=a;u,v=b
  rr=con(r,u);ii=con(s,v);cross=con((r+s)%3,(u+v)%3)
  return np.stack((rr-ii,cross-rr-ii))%3
 def raw(self,vals,subreduce=True):
  out=self.zero()
  for (a,v,j),p in vals.items():
   for x,y,k,r,s in h15.reduce_basis(a,v):
    if k>=self.n: continue
    g=out[BI[x,y,j]]
    g[0,k:]+=r*p[0,:self.n-k]-s*p[1,:self.n-k]
    g[1,k:]+=s*p[0,:self.n-k]+r*p[1,:self.n-k]
  return out%3
 def collect(self,vals,key,p):
  if key not in vals:vals[key]=p.copy()
  else:vals[key]+=p
 def reduceR(self,vals):
  d={}
  if max((key[2] for key in vals),default=0)>2:assert self.rrel is not None
  for (a,v,j),p in vals.items():
   if not p.any():continue
   if j<=2:self.collect(d,(a,v,j),p); continue
   assert j<=6
   # R^j = T^232 (R^(j-2) + G L^3 R^(j-3)).
   # rrel stores T^232 G L^3; the products at j>=5 are
   # recursively reduced after lowering the degree in R.
   tmp=np.zeros_like(p)
   if self.n>self.gamm:tmp[:,self.gamm:]=p[:,:self.n-self.gamm]
   self.collect(d,(a,v,j-2),tmp)
   for (b,w,k),q in self.rparts:
    assert k==0
    self.collect(d,(a+b,v+w,j-3),self.convolve(p%3,q))
  if any(key[2]>2 for key in d):return self.reduceR(d)
  return self.raw(d)
 def mul(self,x,y):
  if not x.any() or not y.any():return self.zero()
  if x is self.one:return y.copy()
  if y is self.one:return x.copy()
  d={}
  yp=self.unpack(y); xp=self.unpack(x)
  if len(xp)*len(yp)>=100:
   return self.reduceR(paired(x,y,self.n))
  for (a,v,j),p in xp:
   for (b,w,k),q in yp:
    self.collect(d,(a+b,v+w,j+k),self.convolve(p,q))
  return self.reduceR(d)
 def cube(self,x):
  vals={}
  for (a,v,j),p in self.unpack(x):
   t=np.zeros_like(p); t[0,::3]=p[0,:(self.n+2)//3]; t[1,::3]=-p[1,:(self.n+2)//3]
   vals[(3*a,3*v,3*j)]=t%3
  return self.reduceR(vals)
 def power(self,x,p):
  if p==0:return self.one
  if p==1:return x
  y=self.power(self.cube(x),p//3)
  for _ in range(p%3):y=self.mul(y,x)
  return y
 def unit(self,x,precision,root=False):
  # x(0)=1, so x^Q=1 through precision once Q*ord(x−1)>precision.
  val=self.low((x-self.one)%3)
  assert val>0,val
  Q=1
  while Q*val<=precision:Q*=3
  return self.power(x,(Q+1)//2 if root else Q-1)
 def coeff(self,x,k,j=0):
  r=s=0
  for i,(a,v,o) in enumerate(B):
   if o!=j:continue
   for t in range(13):
    rr,ss=h15.half(a,v,t)
    if rr or ss:
     re,im=x[i,:,k-t]
     r+=rr*int(re)-ss*int(im);s+=rr*int(im)+ss*int(re)
  return r%3,s%3
 def proj15(self,x15):
  out=self.zero()
  for i,(a,v) in enumerate(h15.BASIS):out[BI[a,v,0],:,:h15.N]=x15[i]
  return out
 def rinit(self,r):
  assert all(j==0 for (a,v,j),_ in self.unpack(r))
  self.rrel=r;self.rparts=self.unpack(r)
 def evaluate(self,u,terms,base,target=None):
  # Baby-step, giant-step: group h into 16s. For each block take
  # difference to base h, preserving original offset shift.
  z=(self.one+u)%3
  width=min(64,max(16,int((self.n/2)**0.5)))
  exps=sorted(terms)
  anchor=exps[0]
  baby=[self.one,z]
  for k in range(2,width):
   if k%3==0:baby.append(self.cube(baby[k//3]))
   else:baby.append(self.mul(baby[-1],z))
  giant=self.mul(baby[-1],z)
  def comp(seq,offset=0):
   if not seq:return self.zero()
   lo=min(seq); delta=lo-anchor
   # Keep pad through full Horner; outer c^lo prefix has order zero.
   groups={}
   for h,c in seq.items():
    k,d=divmod(h-lo,width)
    if 2*(h-lo)>=self.n:continue
    block=groups.setdefault(k,self.zero())
    block+=c*self.shift(baby[d],2*d)
   x=self.zero()
   for k in range(max(groups),-1,-1):
    keep=self.n-2*(k+1)*width
    if x.any() and keep>0:
     small=Ring(keep,self.gamm)
     if self.rrel is not None: small.rinit(self.rrel[:,:,:keep].copy())
     prod=small.mul(x[:,:,:keep].copy(),giant[:,:,:keep].copy())
     x=self.zero()
     x[:,:,2*width:2*width+keep]=prod
    else:x=self.zero()
    if k in groups:x[:,:,:self.n-2*k*width]=(x[:,:,:self.n-2*k*width]+groups[k][:,:,:self.n-2*k*width])%3
   return self.shift(self.mul(x,self.power(z,lo)),2*delta+offset)
  val=comp(terms)
  # Derivative shift still uses original h, so undo temp lo minus one.
  derivative=comp({h-1:(c*h)%3 for h,c in terms.items() if h%3},2)
  if target is not None:val=(val-target)%3
  return self.shift(val,2*(anchor-base)),self.shift(derivative,2*(anchor-base))

def inputs(W,Y):
 w={Fraction(int(k),243):v for k,v in W.items()}
 y={Fraction(int(k),108):v for k,v in Y.items()}
 first={}
 for r in sorted(w):first.setdefault(r.denominator,r)
 assert first=={1:Fraction(1),3:Fraction(5,3),9:Fraction(19,9),27:Fraction(289,27),81:Fraction(6931,81)}
 assert min(y)==1 and y[1]==2 and y[2]==2 and w[Fraction(6931,81)]==1
 assert all((54*r).denominator==1 for r in y)
 f,g,ff,gg={}, {}, {}, {}
 for r,c in w.items():
  h=int((81 if r.denominator==81 else 27)*r)
  d=81 if r.denominator==81 else 27
  assert h%2 and h==d*r
  (gg if d==81 else ff)[h]=c*(-1)**((h-d)//2)%3
  if r<=15:
   d=27 if r.denominator==27 else 9
   h=int(d*r)
   (g if d==27 else f)[h]=c*(-1)**((h-d)//2)%3
 target=h15.zero()
 for r,c in y.items():
  if r<=15:target+=h15.term(int(18*r)-18,r=-c)
 return f,g,ff,gg,target,y
def old(d,f,g,target):
 u=(h15.term(0,a=1)+h15.term(2,r=-1,s=1)+h15.term(0,v=1)+h15.term(4,r=d,s=-1))%3
 orders=[]
 for n in range(10):
  value,a=h15.evaluate(u,f,19,target)
  orders.append(h15.lower(value))
  assert h15.lower((a+h15.ONE)%3)>=6
  if orders[-1]>116:break
  assert orders[-1]>2
  u=(u+h15.mul(value,h15.power((-a)%3,728)))%3
 assert orders[-1]>116
 G,b=h15.evaluate(u,g,289)
 L=h15.power(h15.mul((-a)%3,h15.power(b,728)),365)
 K=h15.power(h15.mul(b,h15.power(h15.cube((-a)%3),728)),365)
 assert h15.lower((h15.mul(h15.mul(K,h15.cube(L)),b)-h15.ONE)%3)>116
 force=h15.mul(G,h15.cube(L))
 assert h15.coefficient(force,232)==[(1,0),(1,0),(2,0)][d]
 print("Degree-15 regression",d,orders,h15.coefficient(force,232),flush=True)
 return u,K,force
def setup(R,y,p):
 target=R.zero()
 for h,c in y.items():
  k=int(54*h)-54
  if k<R.n:target+=R.term(k,re=-c)
 return target%3
def run(d,precision,data,stop=None):
 f,g,ff,gg,tr,y=data
 u15,K,force=old(d,f,g,tr)
 old_u=None
 cutoffs=[256,512,1024,2048,3032] if stop is None else [stop]
 for cut in cutoffs:
  n=(2*precision+1 if cut==3032 else min(2*precision+1,2*(cut+265)+1))
  R=Ring(n)
  target=setup(R,y,precision)
  R.rinit(R.shift(R.proj15(force),464))
  u=R.proj15(u15)
  if old_u is None:u=(u+R.mul(R.proj15(K),R.term(0,j=1)))%3
  else:
   u[:,:,:old_u.shape[2]]=old_u
  for it in range(22):
   v,a=R.evaluate(u,ff,289,target)
   h=R.low(v)
   print("f27 residual",d,cut,it,h,flush=True)
   assert h>116
   if h>cut:break
   assert R.low((a-R.one)%3)>0
   inv=R.unit(a,n//2)
   u=(u-R.mul(v,inv))%3
  else:raise RuntimeError("Newton did not reach cutoff")
  old_u=u
 if stop is not None:return
 G,b=R.evaluate(u,gg,6931)
 assert R.low((b+R.one)%3)>0 and R.low((G+R.one)%3)>0
 w=R.mul(a,R.unit((-b)%3,R.n//2))
 L=R.unit(w,R.n//2,root=True)
 assert R.low((R.mul(R.mul(L,L),b)+a)%3)>3032
 S=R.mul(G,R.cube(L))
 c=R.coeff(S,5600,2)
 tau=(-2*c[0])%3
 print("TRACE",d,precision,c,tau,flush=True)
 return c,tau

if __name__=="__main__":
 if not __debug__:raise RuntimeError("Enable assertions")
 import argparse
 parser=argparse.ArgumentParser()
 parser.add_argument("--seed-json")
 parser.add_argument("--dump-seeds",action="store_true")
 parser.add_argument("--branch",type=int,nargs="+",default=[0,1,2])
 parser.add_argument("--precision",type=int,nargs="+",default=[4000,4200])
 parser.add_argument("--stop",type=int)
 opts=parser.parse_args()
 if not all(p>=3296 for p in opts.precision): parser.error("precision must allow degree 3032 plus the 262-degree Laurent shift")
 if opts.seed_json:
  with open(opts.seed_json) as fi: W,Y=json.load(fi)
 else:
  W=seed("1"*22+"2",1594323,243,-1,123)
  Y=seed("20"+"1"*20+"2",590490,108,1,123)
 if opts.dump_seeds:
  print(json.dumps([W,Y]));sys.exit()
 data=inputs(W,Y)
 for d in opts.branch:
  rows=[run(d,p,data,opts.stop) for p in opts.precision]
  assert all(row==rows[0] for row in rows)

