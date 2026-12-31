from graph import *
from graph import edge as old
from fractions import Fraction as F
cap=100
start=('Z','seed')
def edge(s,a,gap):
 k,*v=s
 if k=='Z' and a and v[0] in ('plus','return','seed','minus'):
  j={'plus':0,'minus':2}.get(v[0],1)
  u=(-a%3,tuple(((-a*(j+int(h==2)))%3,(1-j-int(h==2))%3) for h in range(3)))
  return ('R',a,((1,0),),u,*v),2
 if k=='G' and not a and v[0]=='6':return ('Z','minus'),1
 if k=='R':
  beta,p,u,h,*z=v
  if not a:return ('Z','return',beta),1
  b=(beta-a)%3
  if b:return ('M',b,p,u,a),2
  tag='?';f=None
  if h=='return':
   tag='6' if z[0]==0 else ('fragile' if z[0]==beta else 'late')
   if tag!='late':f=3
  elif any(t for _,t in p):
   j=next(i for i,(_,t) in enumerate(p) if t)
   f=F(5*3**j-1,2*3**j);tag='new'
  elif len(p)==cap: f=F(5,2);tag='new'
  elif u[1][0][1] and len(p)<cap:
   f=F(5,2);tag='new'
  if f or gap:return ('N',tag,p,u,f,a),f
  return None,None
 if k in ('M','N'):
  if k=='M':
   b,p,u,x=v
   if not a:return ('Z','left'),1
   f=F(3,2)
  else:
   tag,p,u,f,pending=v
   if not a:
    if tag=='new':return ('Gnew',2*f),1
    if tag in ('6','late'):return ('G',tag,None),3 if tag=='late' else 1
    return None,None
   b=0;x=pending;f=3/f if f else 3
  l=x-a*b*b
  def add(t,y,z=1):
   h=z*(l*y[0]+a*b*y[1])
   return ((t[0]+h)%3,(t[1]+b*h)%3)
  p=tuple(add(t,y) for t,y in zip(p+((0,0),),((0,0),)+p))
  if len(p)<cap:
   while not any(p[-1]):p=p[:-1]
  p=p[:cap]
  z,w=u;beta=(b+x)%3
  def move(i):
   C0=w[0][0];Ci,Di=w[i];Cn,Dn=w[min(i+1,2)]
   t=z*(l*C0+a*b*w[0][1])
   return ((Cn+t)%3,(Dn-x*(Cn-C0)+b*t)%3)
  u=(z,tuple(move(i) for i in range(3)))
  if len(p)==cap:u=(0,((0,0),)*3)
  return ('R',b,p,u,'plain'),f
 if k=='Gnew':
  return (('Inew',v[0],0),2) if a else (('Z','plus'),1)
 if k=='Inew':
  m,i=v
  if not a:return ('Z','plain' if i and m==F(14,3) else 'clean'),1
  return ('Inew',m,1-i),m/3 if i else 9/m
 return old(s,a,gap)
if __name__=='__main__':
 import graph
 graph.edge=edge
 graph.spectral=lambda gap:None
 d=read('r12');graph.check(d,12)
