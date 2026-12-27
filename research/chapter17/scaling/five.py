from util import *
def one(x,y,w):
 s=len(x[0])
 L=np.array(list(product(range(3),repeat=s)),np.int32)
 D=L[L[np.arange(len(L)),(L!=0).argmax(1)]==1]
 m=x-y
 a=x@D.T%3;b=y@D.T%3
 d=L@m.T%3
 lin=D[((D@m[w==1].T)%3!=0).all(1)]
 def ok(h):
  m2=h[:,w==2];m3=h[:,w==3]
  for i in range(len(h)):
   inds=np.flatnonzero(~(m2[i]&m2).any(1))
   for j in inds[inds>=i]:
    k=np.flatnonzero(~(((m2[i]|m2[j])&m2).any(1)|(m3[i]&m3[j]&m3).any(1)))
    if k.size:return [i,j,k[0]]
 for i in range(len(D)):
  g=(a[:,i,None]*a[:,i:]-b[:,i,None]*b[:,i:])%3
  z=np.ones((g.shape[1],len(L)),bool)
  for k in np.flatnonzero(w==1):z&=(g[k,:,None]!=(3-d[None,:,k])%3)
  for j in np.where(z.any(1))[0]:
   out=np.vstack([np.c_[lin,np.zeros(len(lin),int)],np.c_[L[z[j]],np.ones(z[j].sum(),int)]])
   t=ok((out[:,:-1]@m.T+out[:,[-1]]*g[:,j])%3==0)
   if t:return D[i],D[i+j],out[t]

A,x,y,w=read(12)
J,B=context(12)
s=[0,2,5,7]
for j in [1,3,4,6]:
    assert one(x[:,s+[j]],y[:,s+[j]],w) is None
for j in range(len(J)):
    assert one(np.c_[x[:,s],B[:,j]],np.c_[y[:,s],B[:,j]],w) is None
print('All 19 possible nonzero fifth coordinates excluded at cost one.')
