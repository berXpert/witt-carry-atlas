import boundary as R
from fractions import Fraction
base=R.edge
def edge(pair,a,gap):
 s,k=pair
 if k in [10,11]:
  if a:return None,None
  return ( (('Z','plain'),0) if k==11 else (('pad',),11) ),1
 if k==8 and a==0:
  return (('pad',),10),Fraction(13,12)
 if k==9:
  if a:return None,None
  return (('G','late',None),0),Fraction(12,13)
 if k in (6,7) and a==k-5 and not gap:
  assert s[0]=='R' and s[1]==a and s[4]=='return' and s[5]==3-a
  return (('delayed',),9),Fraction(13,4)
 t,f=base(s,a,gap)
 if not t:return None,None
 j=0
 if s[0]=='Z' and a==0:j=1
 elif k==1 and a:j=1+a
 elif k in (2,3) and a==0:j=2+k
 elif k in (4,5) and a==6-k:j=5+a
 elif k in (4,5) and a==k-3:j=11+a
 elif k in (12,13) and a==k-11:
  assert t[0:2]==('N','fragile')
  j=8
 return (t,j),f
R.edge=edge
R.start=(R.start,0)
import math
from fractions import Fraction as F
def run(cap,gap):
 R.cap=cap
 states=[R.start];ix={R.start:0};adj=[]
 for s in states:
  row=[]
  for a in range(3):
   t,_=R.edge(s,a,gap)
   if not t:continue
   if t not in ix:ix[t]=len(states);states.append(t)
   row.append(ix[t])
  adj.append(row)
 v=[1]*len(states)
 for _ in range(96):v=[sum(v[i] for i in row) for row in adj]
 r=[F(sum(v[i] for i in row),x) for row,x in zip(adj,v)]
 print(cap,gap,len(v),float(min(r)),float(max(r)),math.log(float(min(r)),3),flush=True)
 assert max(r)-min(r)<F(1,10**9)
for n in ([4,5] if __name__=="__main__" else []):
 for g in (False,True):run(n,g)
