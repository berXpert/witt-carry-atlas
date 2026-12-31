from reach import *
from math import comb
def q(a):
 if not a:return 10**9
 r=1
 while a%3==0:r*=3;a//=3
 return r
def ab(u,t):
 # The pairing is {0,t},{1,1+u+t} OR {1,t},{0,1+u+t}.
 k=max(min(q(t),q(u+t)),min(q(t-1),q(u+t+1)))
 return k+int((u+2*t)%(3*k)==0)
def bd(t,u):return min(q(t-u),q(t)+q(u))
def advanceD(col,i):
 x,y=col;X=x+[0,0];Y=y+[0,0]
 for step,(a,b,c,d) in enumerate(M[i],1):
  for j,(p,r) in enumerate(zip(x,y)):
   X[j+step]=(X[j+step]+a*p+b*r)%3
   Y[j+step]=(Y[j+step]+c*p+d*r)%3
 return X,Y
def check():
 for a,b,f in [(0,1,ab),(1,0,lambda t,u:ab(-u,-t)),(1,3,bd),(3,1,bd)]:
  col=([1],[0])
  for i in range(1,56):
   col=advanceD(col,a);c=col
   for j in range(1,56):
    c=advanceD(c,b)
    r=next(k for k,x in enumerate(c[1]) if x)
    assert r==f(i,j),(a,b,i,j,r,f(i,j))
 print('12100 two-count checks passed')
def rk(rows):
 pivots={}
 for row in rows:
  while any(row):
   k=next(i for i,x in enumerate(row) if x)
   if k not in pivots:pivots[k]=[(x*row[k])%3 for x in row];break
   row=[(a-row[k]*b)%3 for a,b in zip(row,pivots[k])]
 return len(pivots)
def ranks(n):
 cols=[([1],[0])];rows=[([0],[1])]
 # Row times generator via transpose
 for k in range(n):
  cols=[advanceD(c,i) for c in cols for i in range(4)]
 for k in range(4):
  M[k]=tuple((a,c,b,d) for a,b,c,d in M[k])
 for k in range(n):rows=[advanceD(c,i) for c in rows for i in range(4)]
 for k in range(4):
  M[k]=tuple((a,c,b,d) for a,b,c,d in M[k])
 rc=rk([x[:n]+y[1:n+1] for x,y in cols]);rr=rk([x[1:n+1]+y[:n] for x,y in rows])
 assert rc==rr==2*n
 print(n,'coefficient cut',rc,'two-count cut',rk([[int(bool(t or u) and bd(t,u)%2==0) for t in range(3**n)] for u in range(3**n)]))
check()
for n in range(1,6): ranks(n)
