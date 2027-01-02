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


if __name__=="__main__":
 print(json.dumps([seed("1"*22+"2",1594323,243,-1,123),seed("20"+"1"*20+"2",590490,108,1,123)]))
