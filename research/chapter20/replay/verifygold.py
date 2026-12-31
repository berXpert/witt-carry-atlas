from stronger import edge,R
from fractions import Fraction as F
import sys
for name in sys.argv[1:]:
 for gap in [False,True]:
  base=[10,18,10,8,10,18,10,8]; active={};n=0;late=frag=0
  for row in open(name):
   w,*vals=row.split()
   if w in ('0','000') and not active:
    s=R.start
    for _ in range(len(w)-1):s,_=edge(s,0,gap)
    active[w]=(s,F(1));continue
   if w[:-1] not in active:continue
   s,r=active[w[:-1]]
   t,f=edge(s,int(w[-1]),gap)
   if t==None:continue
   if t[1]==9:late+=1
   if t[1]==10:frag+=1
   if f!=None:
    r=r*F(f).limit_denominator(10**5)
    assert [int(v) for v in vals]==[v*r for v in base],(w,vals,r,s,t,f)
    n+=1
   active[w]=(t,r)
  print(name,gap,n,late,frag,flush=True)
