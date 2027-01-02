from itertools import product
import numpy as np
elts=list(product(range(3),repeat=3))
def six(x,y):
 a,b,c=x;u,v,w=y
 p,q,r=a*u,b*v,c*w
 h=(a+b)*(u+v)-p-q
 i=(a+c)*(u+w)-p-r
 j=(b+c)*(v+w)-q-r
 return tuple(t%3 for t in (p+j,h+j+r,i+q+r))
def school(x,y):
 z=[0]*5
 for i,a in enumerate(x):
  for j,b in enumerate(y):z[i+j]+=a*b
 for i in [4,3]:
  z[i-2]+=z[i];z[i-3]+=z[i]
 return tuple(t%3 for t in z[:3])
def plus(x,y):return tuple((a+b)%3 for a,b in zip(x,y))
def frob(x):return school(x,school(x,x))
def trace(x):return plus(plus(x,frob(x)),frob(frob(x)))
def neg(x):return plus(x,x)
if __name__=='__main__':
 assert all(six(x,y)==school(x,y) for x in elts for y in elts)
 assert all(trace(x)==(-x[2]%3,0,0) for x in elts)
 assert {plus(frob(x),neg(x)) for x in elts}=={x for x in elts if trace(x)==(0,0,0)}
 print("729 products and 27 traces OK")
