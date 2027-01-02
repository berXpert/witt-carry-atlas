import numpy as np
from collections import Counter
from itertools import product
D=np.load('new112.npy');N=len(D);A=[np.zeros(N,bool)]
for i in range(22):A.append(((D<0)|A[-1][D]).any(axis=1))
def omitted(j,n,w):
 if j<0:
  for t in product('012',repeat=n):yield w+''.join(t)
 elif A[n][j]:
  for a,k in enumerate(D[j]):yield from omitted(k,n-1,w+str(a))
W=set(open('abs19').read().split())
P={w[:5]for w in W}
U={w[5:]for w in W if w[5]=='1'}
assert len(P)==12 and len(U)==8 and len(W)==192
assert W=={x+y for x in P for t in U for y in (t,t.translate(str.maketrans('12','21')))}
assert P=={a+b+c+'00'for a in '12'for b in '012'for c in '12'}
for n in (18,19,20,21):
 L=list(omitted(0,n,''))
 # process batches by backwards boolean preimages for common prefixes via forward image
 def visit(S,L,i):
  if not len(S):return L
  if i==n:return []
  H=[]
  for j in range(3):
   V=[w for w in L if int(w[i])==j]
   if V:
    T=np.unique(D[S,j]);H+=visit(T[T>=0],V,i+1)
  return H
 Q=set(visit(np.arange(N),L,0))
 open("rem112"+str(n),"w").writelines(x+"\n" for x in sorted(Q))
 print(n,len(L),len(Q),flush=True)
 if Q:break
