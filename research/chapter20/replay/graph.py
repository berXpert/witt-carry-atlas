from lang import *
import numpy as np
def edge(s,a,gap):
 k,*v=s
 if k=='Z':
  if not a:return ('Z','plus'),1
  h=v[0];u=-a%3 if h=='left' else None
  return ('T',a,None if h in ('left','plain') else 0,u,*v),2
 if k=='T':
  b,delta,u,h,*z=v
  if not a:return ('Z','return',b),1
  if a!=b:return ('L',(b-a)%3,delta,u,a),2
  tag='L' if u else ('7' if delta else ('5' if h=='plus' else '?'))
  if h=='return':tag='6' if z[0]==0 else ('fragile' if z[0]==b else 'late')
  f={'5':2.5,'L':2.25,'6':3,'fragile':3,'7':7/3}.get(tag)
  if f or gap:return ('P',tag,b,delta,u),f
 if k=='L':
  b,delta,u,x=v
  return (('T',b,None if delta==None else (delta+b*(x-a))%3,u,'plain'),1.5) if a else (('Z','left'),1)
 if k=='P':
  t,b,delta,u=v
  if a:return ('T',0,delta,u,'plain'),{'5':1.2,'L':4/3,'6':1,'fragile':1,'7':9/7}.get(t,3)
  if t in ('5','L','6','late','7'):return ('G',t,u),3 if t=='late' else 1
 if k=='G':
  if not a:return ('Z','clean' if v[0]=='late' else 'plus'),1
  t,u=v
  if t=='L':return ('T',(a+u)%3,None,None,'plain'),2
  if t in ('5','7'):return ('I',0,t),2
  return ('B',a),2
 if k=='I':
  i,t=v
  return (('I',1-i,t),([1.8,5/3] if t=='5' else [27/14,14/9])[i]) if a else (('Z','plain' if t=='7' and i else 'clean'),1)
 if k=='B':return (('T',(-v[0])%3,None,None,'plain'),1.5) if a else (('Z','left'),1)
 return None,None
start=('Z','clean')
def spectral(gap):
 states=[start];edges=[]
 for s in states:
  for a in range(3):
   r,_=edge(s,a,gap)
   if not r:continue
   if r not in states:states.append(r)
   edges.append((states.index(s),states.index(r)))
 A=np.zeros((len(states),)*2,dtype=int)
 for i,j in edges:A[i,j]+=1
 l=max(abs(np.linalg.eigvals(A)))
 v=np.ones(len(A),dtype=object)
 for _ in range(160):v=A@v
 ratios=[Fraction(int(x),int(y)) for x,y in zip(A@v,v)]
 assert min(ratios)>Fraction(str(round(l-1e-10,11))) and max(ratios)<Fraction(str(round(l+1e-10,11)))
 print('gap',gap,len(A),l,math.log(l,3))
 import sympy as sp
def check(d,n):
 for gap in [False,True]:
  spectral(gap)
  seeds=['0']+[w+'00' for w,a in d.items() if len(w)==8 and len(set(scales(a)))>1]
  for st in seeds:
   base=d[st];counts=Counter()
   def walk(w,q,x):
    counts[len(w)]+=1
    assert d[w]==tuple(round(y*x) for y in base),(w,q,x,base,d[w])
    if len(w)==n:return
    for a in range(3):
     r,f=edge(q,a,gap)
     if not r:continue
     if f:walk(w+str(a),r,x*f)
     elif len(w)+2<=n:
      for b in range(3):
       v,m=edge(r,b,gap)
       if v:walk(w+str(a)+str(b),v,x*m)
   walk(st,start if st=='0' else ('Z','plain'),1)
   if st=='0':print(counts)
if __name__=='__main__':
 d=read(sys.argv[1]);check(d,max(map(len,d)))
