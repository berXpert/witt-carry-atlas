import sys
from subprocess import check_output
sys.path.insert(0,'../contact38')
from law import val,sub,scale,cube,hit


def mul(a,b,n):
 def pack(x):
    v=bytearray(3*len(x))
    v[::3]=x
    return int.from_bytes(v,'little')
 u=(pack(a)*pack(b)).to_bytes(3*(len(a)+len(b)),'little')
 return bytes(sum(u[3*i:3*i+3])%3 for i in range(n))
for prefix in sys.argv[2:]:
 for tail in ['1211111121222','1211112121222','2122221212111','2122222212111']:
  w=prefix+tail
  result=check_output([sys.argv[1]],input=f'{w}\n',text=True)
  a,b=(bytes(map(int,r)) for r in result.split())
  x,y=a[26244:52488],b[52488:]
  n=len(x)
  x2=mul(x,x,n)
  e=sub(scale(y,y[0]),x2)
  h=sub(mul(mul(cube(x,n),x2,n),y,n),cube(e[8748:],n),-1)
  A,B=(bytes(i*c%3 for i,c in enumerate(v)) for v in (h,e))
  k=val(A)
  assert val(B)==k and k in (14084,14086,14087,14092)
  v=A[k:];b=B[k:];r=bytes(len(v))
  a=1
  while a<len(v):
     a=min(2*a,len(v))
     if a==2:r=bytes([b[0]])
     r=mul(r,sub(bytes([2])+bytes(a-1),mul(b[:a],r,a)),a)
  Q=mul(r,v,len(v))
  assert mul(Q,b,len(v))==v
  print(w,k,bytes(e[k:k+700]).hex(),Q.hex(),flush=True)
