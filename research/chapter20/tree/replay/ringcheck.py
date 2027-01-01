from math import comb
import numpy as np
def series(a,n):
 u=[comb(a,k)%3 if k%2==0 else 0 for k in range(n)]
 v=[comb(a,k)%3 if k%2==1 else 0 for k in range(n)]
 for i in range(n):v[i]=(v[i]-sum(u[j]*v[i-j] for j in range(2,i+1,2)))%3
 return np.array(v,dtype=np.int64)
for n in (3,9,27,81,243):
 s=np.array([series(a,n) for a in range(n)])
 assert np.unique(s,axis=0).shape[0]==n
 # Direct substitution, one column per power of the inner series
 for b in range(n):
  p=np.eye(n,dtype=np.int64)
  for j in range(1,n):p[j]=np.convolve(p[j-1],s[b])[:n]%3
  assert np.array_equal((s@p)%3,s[np.arange(n)*b%n])
 print('substitution',n,n*n,flush=True)
def cycle(b,N):
 a=1;c=[]
 while a not in c:c.append(a);a=a*b%N
 return c
for m in range(2,10):
 N=3**m
 for b,L in [(35,2*N//9),(5,2*N//3),(7,N//3)]:
  assert pow(b,L,N)==1
  assert all(pow(b,L//p,N)!=1 for p in [2,3] if L%p==0)
print(cycle(35,81))
for i in range(1,4):
 n=81**i;x=35*(n-1)//80
 assert pow(35,[1,829,56233][i-1],n)==x
 print('address',i,n,x)
