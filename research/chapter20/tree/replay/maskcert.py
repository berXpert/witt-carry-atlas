import numpy as np
from collections import Counter
from fractions import Fraction as Q
import sys
sys.path.insert(0, "../..")
from check_gold import log_bounds
g=np.load('latest.npz');A=g['A'];z=int(g['z'])
# minimize respecting the marked entry and sink
C=np.vstack([A,[-1]*3])
r=np.zeros(len(C),dtype=int);r[z]=1;r[-1]=2
while True:
 u,q=np.unique(np.column_stack((r,r[C])),axis=0,return_inverse=True)
 q=q.ravel()
 if len(u)==len(set(r)):break
 r=q
B=q[C[np.unique(q,return_index=True)[1]]];Z=q[z];dead=q[-1]

print(len(B),Z,dead)
def step(st,a):
 ns=frozenset(B[h,i] for h in st for i in ([0] if a=='0' else [1,2]))
 return None if dead in ns else ns
s=frozenset([Z]);S=[s];ix={s:0};paths=[''];rows=[]
for y in S:
 row=[]
 for a in '0s':
  t=step(y,a)
  if t is None:row.append(-1);continue
  if t not in ix:ix[t]=len(S);S.append(t);paths.append(paths[ix[y]]+a)
  row.append(ix[t])
 rows.append(row)
 if len(S)>30000:break
print(len(S),len(rows))
from itertools import product
import math
from fractions import Fraction as F
from check_gold import log_bounds
def go(i,w):
 for a in w:
  if i<0:return i
  i=rows[i][a=='s']
 return i
def can(bs):
 t=[0]
 for i in t:
  for w in bs:
   j=go(i,w)
   if j<0:return False
   if j not in t:t.append(j)
 return len(t)
for a in [1,2,3,4]:
 for b in range(1,12):
  if not can(['0']+['s'*k+'0'*a for k in range(1,b+1)]):print('minimum gap',a,'max',b-1);break
for i in range(1,12):
 bad=[''.join(t) for t in product('s0',repeat=i) if go(0,t)<0 and go(0,t[:-1])>=0]
 print(i,len(bad),bad[:5])
for weights in [(1,1),(1,2)]:
 v=[1]*len(rows)
 for j in range(200):
  h=[sum(weights[a]*v[k] for a,k in enumerate(r) if k>=0) for r in rows]
  if j==199:
   lo=min(F(y,x) for y,x in zip(h,v)); hi=max(F(y,x) for y,x in zip(h,v))
   print(weights,int(lo*10**12),int(hi*10**12)+1)
   for b in (2,3):
    print(b,int(log_bounds(lo)[0]/log_bounds(F(b))[1]*10**10))
  v=h
# zero return words, all choices safe, 0,1 indicating prescribed digit or free sign
for i in range(1,16):
 y=[[] for _ in range(2)]
 for w in product('s0',repeat=i):
  if go(0,w)==0:y[0].append(w)
  if go(0,w)>=0:y[1].append(w)
 print(i,*[(len(v),sum(2**w.count('s') for w in v)) for v in y])
