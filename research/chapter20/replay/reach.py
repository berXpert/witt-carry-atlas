import itertools
from collections import deque
W=['2111','2112','2211','2212']
# (top left,top right,bottom left,bottom right), increments by z,z^2
M=[((1,0,-1,-1),(-1,1,-1,1)),((0,1,1,0),(0,0,0,0)),((0,-1,0,0),(0,-1,0,-1)),((-1,0,-1,1),(0,0,0,0))]
def advance(x,i,rev=False):
 u=(0,)+x
 top=[1];bottom=[0];y=[0]
 for h in range(1,len(u)):
  a=0;b=u[h]
  for k,co in enumerate(M[i],1):
   if h<k:break
   p,q,r,s=co
   if rev:p,q,r,s=s,-q,-r,p
   a+=p*(h==k)+q*u[h-k];b+=r*(h==k)+s*u[h-k]
  top.append(a%3)
  y.append((b-sum(top[j]*y[h-j] for j in range(1,h)))%3)
 return tuple(y[1:])
def breadth(m,r):
 zero=(0,)*m;dist={zero:''};queue=deque([zero])
 while queue and len(dist)<3**m:
  x=queue.popleft()
  for i in range(4):
   y=advance(x,i,r)
   if y not in dist:
    dist[y]=dist[x]+str(i);queue.append(y)
 assert len(dist)==3**m
 return dist
if __name__=='__main__':
 for m in range(1,10):
  a,b=breadth(m,False),breadth(m,True)
  w=min((len(w),w) for x,w in a.items() if x[-1] and not any(x[:-1]))[1]
  print(m,len(a),max(map(len,a.values())),max(map(len,b.values())),''.join('ABCD'[int(i)] for i in w),5*3**m-1,flush=True)
