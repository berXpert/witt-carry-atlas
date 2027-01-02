"""All suffix viability sets, reading masks backwards. No census of infinite masks."""
import numpy as np
from itertools import product
from collections import deque
def study(name):
 D=np.load(name+'.npy')
 def step(v,c):
  u=np.r_[v,False]
  return u[D[:,0]] if c=='0' else u[D[:,1]]|u[D[:,2]]
 S=[np.ones(len(D),bool)]
 ids={S[0].tobytes():0}
 T=[]
 for v in S:
  row={}
  for c in '0s':
   w=step(v,c)
   if w.tobytes() not in ids:
    ids[w.tobytes()]=len(S);S.append(w)
   row[c]=ids[w.tobytes()]
  T.append(row)
 U=np.logical_and.reduce(S)
 assert U[0] and np.array_equal(step(U,'0')&step(U,'s'),U)
 def image(w):
  I=set(range(len(S)))
  for c in reversed(w):I={T[i][c] for i in I}
  return tuple(sorted(I))
 bad=['']
 for n in range(1,8):
  bad=[w+c for w in bad for c in '0s' if len(image(w+c))>1]
 assert set(bad)=={'s'*7,'s'*6+'0'}
 # A zero prepended to either ambiguity resolves it. Repeated s stays ambiguous.
 queue=deque(map(image,bad)); seen=set()
 while queue:
  J=queue.popleft()
  if J in seen:continue
  seen.add(J)
  assert len({T[i]['0']for i in J})==1
  K=tuple(sorted({T[i]['s']for i in J}))
  assert len(K)>1
  queue.append(K)
 print(name,len(D),len(S),U.sum(),seen)
for name in ('new192','new624','new272','new184','new112'):
 if __import__("os").path.exists(name+".npy"):study(name)
