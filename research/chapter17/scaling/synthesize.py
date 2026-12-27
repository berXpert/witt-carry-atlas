"""Deterministic construction replay, tested on NumPy 2.3.5."""
from util import *
import json

# Store ternary vectors as two disjoint Python-integer masks.
def packed(a):
 p=np.packbits(a==1,axis=1,bitorder='little')
 q=np.packbits(a==2,axis=1,bitorder='little')
 return [(int.from_bytes(x,'little'),int.from_bytes(y,'little')) for x,y in zip(p,q)]
def add(a,b,c,d):
 e=~(a|b);f=~(c|d)
 return (a&f)|(c&e)|(b&d),(b&f)|(d&e)|(a&c)
def solve(M,ids,rng,tries=100):
 # Impose nonzero differences on the required rows. Pivot RHS signs are
 # free choices. A dependent row becomes an inequality in those signs.
 # Repair violations by randomized flips. Failure has no proof value.
 T={};con=[]
 for i in ids:
  a,b=M[i]
  r=s=0
  while a|b:
   k=(a|b)&-(a|b)
   if k not in T:
    if b&k:a,b=b,a;r,s=s,r
    j=1<<len(T)
    r|=j
    T[k]=(a^k,b,r,s)
    break
   x,y,u,v=T[k]
   if a&k:a,b=add(a^k,b,y,x);r,s=add(r,s,v,u)
   else:a,b=add(a,b^k,x,y);r,s=add(r,s,u,v)
  else:con.append((r,s))
 rank=len(T)


 print('need',len(ids),'rank',rank,'deps',len(con),'max',max([t.bit_length() for t in T],default=0),flush=True)
 def dot(a,b,z,o):
  return (((a&z)|(b&o)).bit_count()-((b&z)|(a&o)).bit_count())%3
 for it in range(tries):
  z=int.from_bytes(rng.bytes((rank+7)//8),'little')&((1<<rank)-1)
  o=z^((1<<rank)-1)
  for itr in range(30):
   bad=[(a,b) for a,b in con if dot(a,b,z,o)==0]
   if not bad:break
   for a,b in bad:
    if not a|b:return None
    if dot(a,b,z,o):continue
    t=(a|b)
    j=int(rng.integers(t.bit_count()))
    for _ in range(j):t&=t-1
    k=t&-t
    z^=k;o^=k
  else:continue
  w=h=0
  for k,(a,b,r,s) in sorted(T.items(),reverse=True):
   l=(dot(r,s,z,o)-dot(a,b,w,h))%3
   if l==1:w|=k
   elif l==2:h|=k
  return np.array([((w>>i)&1)+2*((h>>i)&1) for i in range(max(w.bit_length(),h.bit_length()))],np.int32)
def main(n,degree,seed,lim=0):
 A,x,y,w=read(n)
 R=np.unique(np.column_stack((np.minimum(x@3**np.arange(len(A)),y@3**np.arange(len(A))),np.maximum(x@3**np.arange(len(A)),y@3**np.arange(len(A))))),axis=0,return_index=True)[1]
 x=x[R];y=y[R];w=w[R]
 rng=np.random.default_rng(seed)
 N=x.shape[1]
 F=rng.integers(3,size=(78,2,N),dtype=np.int32)
 def polys(t):
  q=np.prod((t@F.reshape(-1,N).T%3).reshape(len(t),-1,2),axis=2)%3
  l=[t]
  for i in range(len(F)):
   l+=[q[:,i,None],q[:,i,None]*t]
   if degree==4:l+=[q[:,i,None]*q[:,:i+1]]
  return np.hstack(l).astype(np.int16)
 K=(polys(x)-polys(y))%3
 print(n,degree,K.shape,flush=True)
 M=packed(K)
 needed=w.copy();tc=[]
 for j in range(3):
  ids=np.flatnonzero(needed==1)
  if lim>0 and j<2:
   ids=np.r_[ids,rng.choice(np.flatnonzero((w==2)&(needed>1)),max(0,lim-len(ids)+sum(w==1)),replace=False)]
  z=solve(M,ids,rng,tries=15)
  if z is None:return
  if j<2:
   for _ in range(60):
    y=K[:,:len(z)]@z%3
    def cost(y):
     return 1000*np.count_nonzero(y[ids]==0)+np.count_nonzero((y==0)&(w==2))+0.4*np.count_nonzero((y==0)&(w==3)&(needed==2))
    v=cost(y)
    c=rng.integers(len(z))
    for m in (1,2):
     alt=(y+m*K[:,c])%3
     if cost(alt)<v:z[c]=(z[c]+m)%3;break
  miss=K[:,:len(z)]@z%3==0
  print('misses',[(w[miss]==k).sum().item() for k in (1,2,3)],flush=True)
  assert not miss[ids].any()
  needed-=miss
  tc.append(z)
 assert min(needed)>0
 print('success',n,degree,seed,lim,list(map(len,tc)))
 return dict(F=F,**{str(k):z for k,z in enumerate(tc)})

def contextual(n):
 A,x,y,w=read(n)
 J,B=context(n)
 s=np.array({16:[0,2,3,5,7,9,11],20:[0,2,3,5,6,8,9,11]}[n])
 rng=np.random.default_rng(1)
 ix=rng.permutation(len(J))
 U=(x-y).astype(np.int16)
 H=np.hstack([np.ones((len(x),1),np.int16),B[:,ix].astype(np.int16)])
 K=(U[:,None,s]*H[:,:,None]).reshape(len(x),-1)%3
 M=packed(K)
 needed=w.copy()
 tc=[]
 for j in range(3):
  ids=np.flatnonzero(needed==1)
  if n==16 and j<2:
   ids=np.r_[ids,rng.choice(np.flatnonzero((w==2)&(needed>1)),max(0,115-len(ids)+sum(w==1)),replace=False)]
  z=solve(M,ids,rng,tries=10)
  assert z is not None
  miss=K[:,:len(z)]@z%3==0
  assert not miss[ids].any()
  needed-=miss
  tc.append(z)
 assert min(needed)>0
 return dict(ix=ix,s=s,**{str(k):z for k,z in enumerate(tc)})

def diag(M):
    # symmetric form over F3. Pair opposite signs as a difference of squares.
    N=(2*(M+M.T))%3
    B={1:[],2:[]}
    while N.any():
        ix=np.flatnonzero(N.diagonal())
        if len(ix):r=N[ix[0]];k=r[ix[0]]
        else:
            i,j=np.argwhere(N)[0]
            r=(N[i]+N[j])%3;k=(r[i]+r[j])%3
        B[k].append(r)
        N=(N-k*np.outer(r,r))%3
    out=[]
    while B[1] and B[2]:
        x,y=B[1].pop(),B[2].pop()
        out.append(((x-y)%3,(x+y)%3))
    for k,L in B.items():
        while len(L)>=3:
            x,y,z=L.pop(),L.pop(),L.pop()
            # kx²+ky²=-k(x+y)²-k(x-y)²
            a,b=x+y,x-y
            out.append(((z-a)%3,(k*(z+a))%3))
            L.append(b%3)
            if len(L)>1:
                t=L[-2]
                L.pop();L.pop()
                out.append(((t-b)%3,(k*(t+b))%3))
            else:
                L.pop();out.append((b%3,(-k*b)%3))
        for t in L:out.append((t,k*t%3))
    X=sum((np.outer(u,v) for u,v in out),np.zeros_like(M))
    assert not ((X+X.T-M-M.T)%3).any()
    return out
def string(x):return ''.join(map(str,x))
def active(n,degree,seed):
    d=main(n,degree,seed,{(16,3):125,(16,4):90,(20,4):410}[n,degree])
    A=read(n)[0];m=len(A);F=d['F']
    R=[];t=0
    for k in range(3):
        z=d[str(k)]
        r=m;g=0
        while r<len(z):
            g+=1;r+=1+m+(g if degree==4 else 0)
        t=max(t,g)
        R.append((np.pad(z,(0,r-len(z))),g))
    C={'n':n,'axes':A,'first':[[string(u),string(v)] for u,v in F[:t]],'outputs':[]}
    for z,g in R:
        M=np.zeros((m+t,m+t),int)
        b=np.zeros(m+t,int);b[:m]=z[:m];r=m
        for i in range(g):
            b[m+i]=z[r];r+=1
            u=m+(i+1 if degree==4 else 0)
            M[m+i,:u]=z[r:r+u];r+=u
        if degree==4:prods=diag(M)
        else:prods=[(M[:,i],np.eye(m+t,dtype=int)[i]) for i in range(m) if M[:,i].any()]
        C['outputs'].append([string(b),[[string(u),string(v)] for u,v in prods]])
    return C
def passive(n):
    d=contextual(n)
    A=read(n)[0];J=context(n)[0]
    s=d['s'];m=len(s)
    P=[np.pad(d[str(k)],(0,(len(J)+1)*m-len(d[str(k)]))).reshape(-1,m) for k in range(3)]
    sub=np.flatnonzero(np.vstack([t[1:].T for t in P]).any(0))
    C={'n':n,'axes':[A[i] for i in s]+[J[i] for i in d['ix'][sub]],'first':[],'outputs':[]}
    for k,t in enumerate(P):
        for i in range(m):
            C['first'].append(['0'*i+'1'+'0'*(m+len(sub)-1-i),'0'*m+string(t[1:,i][sub])])
        C['outputs'].append([string(t[0])+'0'*len(sub)+''.join(str(int(j//m==k)) for j in range(3*m)),[]])
    return C
def build():
    data={'16-cubic':active(16,3,19),'16-quartic':active(16,4,1),'20-quartic':active(20,4,2),'16-context':passive(16),'20-context':passive(20)}
    for label,c in data.items():
        print(label,len(c['axes']),len(c['first']),[len(p) for b,p in c['outputs']],len(c['first'])+sum(len(p) for b,p in c['outputs']))
    return json.dumps(data,indent=1)+'\n'
if __name__=='__main__':
    assert build()==(Path(__file__).resolve().parent/'circuits.json').read_text()
    print('All five large circuits regenerated.')
