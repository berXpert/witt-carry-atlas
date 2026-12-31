import boundary
from tally import read,Counter
import sys
d=read(sys.argv[1])
D=d['']
active={'':(None,tuple((3*a//2,3*a) for a in D),None)}
def push(w,bounds,t):
 res=[]
 for x,(u,v) in zip(d[w],bounds):
  f=min(u,2*x if t!='0' else x)
  odd=min(v,4*x if t!='0' else v,3*f)
  even=min(3*u,6*x if t!='0' else 3*u,3*odd)
  res.append((min(odd,even),even))
 return tuple(res)
def lock(w,bounds):
 return all(u>x for (u,v),x in zip(bounds,d[w]))
def classify(w,bounds):
 if lock(w,bounds):return 'zero'
 if all(u>=x for (u,v),x in zip(bounds,d[w])):return 'equal'
 return 'low'
G={}; results=Counter();waiting={}
for w,p in d.items():
 if not w or w[:-1] not in active or any(10*y!=p[0]*x for x,y in zip(D,p)):continue
 s,z,a=active[w[:-1]]
 t=w[-1];z=push(w[:-1],z,t)
 if len(w)==1:s=boundary.start
 elif s:
  old=s;s,f=boundary.edge(s,int(t),False)
  if not s:a=(old[0],old[-1] if old[0]=='R' else 'other',len(w))
 active[w]=(s,z,a)
 if len(w)==11:
  if not s:G[w]=z
  modes=''.join(q for q in '012' if all(10*y==d[w+q][0]*x for x,y in zip(D,d[w+q])) and lock(w+q,push(w,z,q)))
  tag=classify(w,z)
  results[bool(s),tag,modes]+=1
  if '0' not in modes:print('sign required by certificate',w,modes)
  if not s:assert "0" in modes
  if not modes and tag!='zero':waiting[w]=z
assert len(G)==5050 and sum(results.values())==42083 and not waiting
print(len(G),results,'waiting',len(waiting))
for w in list(waiting)[:5]: print(w,d[w],waiting[w],active[w][2])
print('first undecided',Counter(v[2][2] for k,v in active.items() if k in G))
print('universal-risk',Counter(w[:3] for w in waiting))
