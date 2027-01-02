from real import *
from field import *
# normalized X=A/T, Z=V/T², Y=R/T^116. Half-index keys.
@cache
def red(a,v):
 return [(i,j,k+2*i+4*j-2*a-4*v,c) for i,j,k,c in reduceAV(a,v)]
def add(z,key,c):
 t=plus(z.get(key,(0,0,0)),c)
 if any(t):z[key]=t
 else:z.pop(key,None)
def combine(*args):
 z={}
 for m,x in args:
  for key,c in x.items():add(z,key,c if m%3==1 else neg(c))
 return z
def cube(x):
 z={}
 for (a,v,k),c in x.items():
  b=frob(c)
  for i,j,t,r in red(3*a,3*v):
   add(z,(i,j,3*k+t),b if r==1 else neg(b))
 return z
def read(x,offset):
 return {(a,v,int(k)+2*a+4*v-offset):tuple(map(int,x[a,v,:,k])) for a,v in basis for k in np.flatnonzero(x[a,v].any(axis=0))}
def split(h):
 q=1;s={}
 while any(0<3*k<=2*a+4*v for a,v,k in h):
  s=combine((1,s),(1,h))
  h=cube(h);q*=3;assert q<=243
 assert (0,0,0) not in h
 return q,s,{key:b for key,b in h.items() if key[2]>0}
# A moment table stores [T^(k/2)] X^a Z^v U with lo <= k <= hi
# for each lower monomial. Outside the stored range we use zero.
order=sorted(basis,key=lambda p:p[::-1])
def fc(x):
 a,b,c=x
 return np.array([(a+b+c)%3,(b+2*c)%3,c%3])
def con(x,y,n,schoolbook=False):
 def m(a,b):return gconv(a.astype(nu),b.astype(nu),n,3).astype(np.int32)
 a,b,c=x;u,v,w=y
 p,q,r=m(a,u),m(b,v),m(c,w)
 if schoolbook:h,i,j=m(a,v)+m(b,u),m(a,w)+m(c,u),m(b,w)+m(c,v)
 else:
  h=m((a+b)%3,(u+v)%3)-p-q
  i=m((a+c)%3,(u+w)%3)-p-r
  j=m((b+c)%3,(v+w)%3)-q-r
 return np.array([p+j,h+j+r,i+q+r])%3
def action(h,U,schoolbook=False):
 # Multiply U by h, reducing each product of lower basis monomials.
 lo,x=U
 l=min(k for a,v,k in h);m=max(k for a,v,k in h)-l+1
 y=np.zeros((3,3,3,m),np.int32)
 for (a,v,k),c in h.items():y[a,v,:,k-l]=c
 n=m+x.shape[-1]-1
 z=np.zeros((3,3,3,n+24),np.int32)
 for a,v in basis:
  for i,j in basis:
   for b,w,t,c in red(a+i,v+j):
    assert -24<=t<=0
    z[a,v,:,24+t:24+t+n]+=c*con(y[i,j],x[b,w],n,schoolbook)
 return lo+l-24,z%3
def window(U,l,h):
 lo,x=U
 z=np.zeros((3,3,3,h-l+1),np.int32)
 i=max(l,lo);j=min(h+1,lo+x.shape[-1])
 if i<j:z[...,i-l:j-l]=x[...,i-lo:j-lo]
 return z
def linear(l,h,*terms):
 return l,sum(c*window(t,l,h) for c,t in terms)%3
def mon(a,v):return {(a,v,0):(1,0,0)}
def ninth(h):return cube(cube(h))
def descend(U,l,h):
 # Recover coefficients of M*Y from those of M*Y^9 using M^9.
 z=np.zeros((3,3,3,h-l+1),np.int32)
 for a,v in basis:
  for (i,j,k),c in ninth(mon(a,v)).items():
   z[a,v]+=c[0]*window(U,9*l-k,9*h-k)[i,j,:,::9]
 return l,fc(z.transpose(2,0,1,3)%3).transpose(1,2,0,3)
def moments(H,j,prev,l,h,constant,schoolbook=False):
 # C^3 = D C + D E where C lists X^a Z^v Y^j, D is the
 # lower triangular Frobenius matrix, E=(Y+H)^j-Y^j times the basis.
 if j:
  E=action(H,prev[0],schoolbook)
  if j==2:
   a=action(H,E,schoolbook);b=action(H,prev[1],schoolbook)
   E=linear(l*3,h+24,(1,a),(2,b))
  e=window(E,3*l,h+24)
 else:e=np.zeros((3,3,3,h+25-3*l),np.int32)
 x=np.zeros((3,3,3,h-l+25),np.int32)
 for a,v in order:
  rhs=np.zeros((3,h-3*l+1),np.int32)
  for i,b,t,c in red(3*a,3*v):
   rhs+=c*e[i,b,:,-t:h-3*l+1-t]
   if (a,v)==(i,b):
    assert t==0
    sign=c
   else:
    assert (b,i)<(v,a) and -24<=t<=0
    s=max(3*l,l+t)
    rhs[:,s-3*l:]+=c*x[i,b,:,s-t-l:h-t-l+1]
  rhs%=3
  y=x[a,v]
  y[:,-l]=constant[a,v]
  for k in range(l,0):
   u=rhs[:,3*k-3*l].copy()
   if 3*k>=l:u+=sign*y[:,3*k-l]
   y[:,k-l]=fc(fc(u%3))
  assert np.array_equal(fc(y[:,-l]),(sign*y[:,-l]+rhs[:,-3*l])%3),(a,v,y[:,-l],sign,rhs[:,-3*l])
  assert h==0
 return l,x[...,:h-l+1].copy()
def base(l,h):
 z=np.zeros((3,3,3),np.int32);z[0,0,0]=1
 return moments({},0,[],l,h,z)
def sliced(H):
 q,s,h=split(H)
 assert q==9
 minus={key:b for key,b in ninth(H).items() if key[2]<=0}
 z=np.zeros((3,3,3),np.int32)
 M=base(-8,0)
 N=moments(minus,1,[M],-710,0,z)
 NN=moments(minus,2,[M,N],-1410,0,z)
 # Strictly positive solution J=-sum h^(3^i), discard only terms
 # with lower bound above the readout including the N and M weights.
 J={}
 while h:
  h={key:b for key,b in h.items() if 3*key[2]-2*key[0]-4*key[1]<=3*57000}
  J=combine((1,J),(-1,h));h=cube(h)
 log('positive polynomial',len(J))
 JM=action(J,M)
 JN=action(J,N)
 JJ=action(J,JM)
 high=9*6064+48
 Y=linear(-710,high,(1,N),(1,JM))
 YY=linear(-1410,high,(1,NN),(2,JN),(1,JJ))
 return [M,descend(Y,-90,6064),descend(YY,-170,6064)]
def at(P,U,shift=0):
 out=(0,0,0)
 for j,t in enumerate(U):
  for (a,v,k),c in read(P[:,:,j],0).items():
   i=6064-232*(j+shift)-k-t[0]
   if 0<=i<t[1].shape[-1]:out=plus(out,school(c,tuple(map(int,t[1][a,v,:,i]))))
 return out
def run(p):
 data=np.load('result%d.npz'%p);P=data['P']
 H=read(data['B'],696)
 U=sliced(H)
 u=at(P,U)
 v=at(P[:,:,[1,2]]*np.array([1,2])[None,None,:,None,None]%3,U[:2],1)
 w=at(P[:,:,[2]],U[:1],2)
 assert tuple(coeff(P[:,:,2],5600))==w
 assert (u,v,w)==((2,0,1),(0,1,2),(2,2,0))
 log('UVW',u,v,w)
 for j in Q:
  c=tuple((x+j*y+j*j*z)%3 for x,y,z in zip(u,v,w))
  log('j',j,c,trace(c),neg(trace(c)))
if __name__=='__main__':
 for p in sys.argv[1:]:run(int(p))
