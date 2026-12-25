from math import comb
from collections import defaultdict
def mult(A,B):
 c=defaultdict(int)
 for (z,i),x in A.items():
  for (t,j),y in B.items():
   if i&j or t+z>=4: continue
   c[z+t,i|j]+=x*y
 return c
def add(c,A,factor=1,shift=0):
 for (h,k),x in A.items():
  if h+shift<4:c[h+shift,k]+=factor*x
A={};D={};C={}
for m in range(1,13):
 a=defaultdict(int)
 for j in range(1,min(5,2**m)):a[j-1,0]=-4*comb(2**m,j)//2**m
 for k in range(1,min(m,3)):
  h=C[m-k]
  for _ in range(k):h=mult(h,h)
  add(a,h,-4//2**k,2**k-1)
 assert all(x%4==0 for x in a.values())
 A[m]={k:1 for k,x in a.items() if x//4%2}
 C[m]=A[m].copy()
 if m>=3:C[m][0,2**(m-3)]=1
 if m<=2:continue
 d=defaultdict(int)
 add(d,C[2] if m==3 else mult(C[m-1],D[m-1]))
 if m>=4:
  h=C[m-2]
  add(d,mult(mult(h,h),h if m==4 else mult(h,D[m-2])),1,1)
 D[m]={k:1 for k,x in d.items() if x%2}
 s={(h, (2**(m-3)-1)^i) for h,i in D[m] if ((2**(m-3)-1)^i)%(2**max(0,m-6+h))==0}
 if m>=6:
    state=(sorted((h,k*8//2**(m-3)) for h,k in s),sorted((h,k*8//2**(m-3)) for h,k in A[m]))
    if m==6: reference=state
    assert state==reference
 if m>=4:
    value=int((3,2**(m-4)-1) in D[m])
    assert value==int(m!=6)
    print(m-1,value)
