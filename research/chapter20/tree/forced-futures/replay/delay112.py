import numpy as np
from collections import Counter,defaultdict
from itertools import product
D=np.load('new112.npy');N=21
A=[np.zeros(len(D),bool)]
for j in range(N):A.append(((D<0)|A[-1][D]).any(axis=1))
T=defaultdict(set);B=Counter()
def scan(i,w):
 if i<0:
  m=''.join('s' if d!='0' else '0'for d in w);b=''.join(d for d in w if d!='0')
  B[m]+=1
  for v in product('0s',repeat=N-len(w)):
   T[m+''.join(v)].add(b)
 elif A[N-len(w)][i]:
  for d,j in enumerate(D[i]):scan(j,w+str(d))
scan(0,'')
for n in range(18,22):
 t=[b for m,b in B.items() if len(m)==n];print('first',n,len(t),sum(t))
print('affected masks',len(T))
C=Counter();Z=Counter()
for m,V in T.items():
 P={b:next(i+1 for i,x in enumerate(m)if m[:i+1].count('s')==len(b))for b in V}
 # exact failure depth for compressed prefixes
 P={}
 for b in V:
  i=0;it=iter(b)
  for j,d in enumerate(m):
   i=D[i,0 if d=='0' else int(next(it))]
   if i<0:P[b]=j+1;break
 for k in range(m.count('s'),0,-1):
  for b in list(P):
   if len(b)==k and b[-1]=='1' and b[:-1]+'2' in P:
    P[b[:-1]]=max(P.pop(b),P.pop(b[:-1]+'2'))
 assert '' not in P
 for b,t in P.items():
  j=[i+1 for i,d in enumerate(m)if d=='s'][len(b)-1]
  C[t-j]+=1
  Z[t-j]+=2**(m.count('s')-len(b))
print(C,Z)
print('universal masks',len(Counter(''.join('s'if d!='0' else d for d in w)for w in open('rem11221').read().split())))
