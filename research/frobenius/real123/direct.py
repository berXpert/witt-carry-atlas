"""Independent evaluation at all three translated roots. No interpolation."""
from moments import *
K=6064*9
n=K+1500
R=Ring(n)
def pow9(x):
 z=R.zero()
 z[:,:,0]=resize(x,n)
 return R.cube(R.cube(z))[:,:,0]
def negative(h):
 # Work in A,V, using T^1050 H- to avoid Laurent arithmetic.
 size=4300
 B=np.zeros((3,3,3,size),np.int32)
 for (a,v,t),c in h.items():B[a,v,:,2100+t-2*a-4*v]=c
 tables=[]
 for j in range(3):
  low=-24-700*j
  tab=np.zeros((3,3,3,1-low),np.int32)
  for a,v in order:
   D=Ring(size).cube(Ring(size).term(0,a=a,v=v))
   # Construct M^3*(N+H-)^j before any coefficient lookup.
   terms=[D]
   for _ in range(j):terms.append(raw(terms[-1],B,1))
   rhs=np.zeros((3,1-3*low),np.int32)
   diag=None
   for r in range(j+1):
    lag=2100*r+6*a+12*v
    for i,b in basis:
     p=terms[r][i,b,0]
     if not p.any():continue
     if r==0 and (i,b)==(a,v):
      assert np.count_nonzero(p)==1
      diag=int(p[0,lag-2*i-4*b]);assert diag in (1,2)
      continue
     l,x=tables[j-r] if r else (low,tab)
     start=l-lag+2*i+4*b
     assert start>=3*low
     if start<=0:
      rhs[:,start-3*low:]+=(2 if j==2 and r==1 else 1)*con(p,x[i,b],1-start,True)
   y=tab[a,v]
   y[0,-low]=int(a==v==j==0)
   for k in range(low,0):
    z=rhs[:,3*k-3*low].copy()
    if 3*k>=low:z+=diag*y[:,3*k-low]
    y[:,k-low]=frob(frob(tuple(map(int,z%3))))
   assert np.array_equal(fc(y[:,-low]),(rhs[:,-3*low]+diag*y[:,-low])%3),(a,v,j,rhs[:,-3*low],diag,y[:,-low])
  if j==0:assert np.array_equal(tab,base(low,0)[1])
  tables.append((low,tab))
 return tables

def direct(p):
 data=np.load('result%d.npz'%p)
 P=data['P']
 # B^9 = T^3132 (H- + H+), work in A,V coordinates.
 B=pow9(data['B'])
 negpart={};pos=R.zero()
 for a,v in basis:
  for k in np.flatnonzero(B[a,v].any(axis=0)):
   t=int(k)-6264+2*a+4*v
   if t<=0:
    assert t or a or v
    negpart[a,v,t]=tuple(map(int,B[a,v,:,k]))
   else:
    assert 3*t>2*a+4*v
    pos[a,v,0,:,k-6264+12]=B[a,v,:,k]
 # T^6 J, using J=J^3-H+ and the lower valuation as stop test.
 J=R.zero()
 while R.low(pos)<R.n//2:
  J=(J-pos)%3
  # Leave headroom for the Laurent shift on every iteration.
  big=Ring(n+24)
  z=big.cube(resize(pos,n+24))
  assert not z[...,:24].any()
  pos=z[...,24:].copy()
 log('positive tail done')
 M,N,NN=negative(negpart)
 # T^1044(N+J+j) is R_j^9. Products below use NTT in unnormalized A,V.
 Q=R.zero()
 for i in Qrange:
  t=2088*i
  Q[:,:,i,...,t:]=pow9(P[:,:,i])[...,:n-t]
 for j in Qrange:
  root=J[:,:,0].copy()
  root[0,0,0,12]=j
  def times(x):
   z=raw(x,root,1)
   assert not z[...,:12].any()
   return resize(z[...,12:],n)
  use=Q.copy();use[:,:,0]=0
  first=times(use)
  extra=R.zero()
  extra[:,:,0]=first[:,:,2]
  C=Q.copy()
  C[:,:,0]+=first[:,:,1]+times(extra)[:,:,0]
  C[:,:,1]+=2*first[:,:,2]
  C%=3
  c=(0,0,0)
  for r,(l,x) in enumerate([M,N,NN]):
   for a,v in basis:
    for idx in np.flatnonzero(x[a,v].any(axis=0)):
     b=C[a,v,r,:,K-2*a-4*v-l-idx]
     c=plus(c,six(tuple(map(int,b)),tuple(map(int,x[a,v,:,idx]))))
  val=frob(c)
  roots=[x for x in elts if plus(frob(x),neg(x))==val]
  assert val==[(2,0,1),(1,0,0),(1,1,2)][j]
  assert len(roots)==(3 if j==1 else 0)
  log('direct' ,j,val,trace(val),neg(trace(val)),roots)
if __name__=='__main__':
 Qrange=range(3)
 for p in sys.argv[1:]:direct(int(p))
