import csv, itertools
def code(k):
 r=1
 while 3**r<2*(k+r)+1:r+=1
 units=[3**j for j in range(r)]
 cols=units.copy()
 for i in range(1,3**r):
  if len(cols)==r+k:break
  if i not in units and i//(3**(len(base(i))-1))==1:cols.append(i)
 assert len(cols)==k+r and 3**(r-1)<2*(k+r-1)+1
 if k in (9,17,18,19683):
  def mul(a,t):return tuple((b*t)%3 for b in base(a)+[0]*(r-len(base(a))))
  dec={mul(a,t):(a,t) for a in cols for t in (1,2)}
  assert len(dec)==2*len(cols)
  with open('parity%d.csv'%k,'w') as f:
   w=csv.writer(f);w.writerow(['symbol']+list(range(1,r+1)))
   for i,a in enumerate(cols):
    x=mul(a,1);assert dec[x]==(a,1)
    w.writerow([('parity%d'%(i+1)) if i<r else 'data%d'%(i-r+1),*x])
 return k+r
def base(i):
 a=[]
 while i:a.append(i%3);i//=3
 return a
for k in [9,17,18,19683]:print(k,k+1,code(k))
