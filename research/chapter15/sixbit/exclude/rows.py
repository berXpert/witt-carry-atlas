from itertools import combinations
def square(a):
 b=[0]*(2*len(a)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(a): b[i+j]+=x*y
 return b
def row(w):
 powers=[[1,1]]
 for k,d in enumerate(w+'0',1):
  powers=list(map(square,powers))
  q=1<<k
  h=[1+sum(int(a)<<i for i,a in enumerate(w[:k],1))]+[0]*(q-1)+[1]
  for i,f in enumerate(powers):
   for j,x in enumerate(f): h[j]-=x<<i
  assert all(x%q==0 for x in h)
  powers.append([x//q for x in h[:-1]])
 return sum((x%2)<<j for j,x in enumerate(powers[-1]))
def rows(m):return [row(format(i,f'0{m}b')) for i in range(1<<m)]
if __name__=='__main__':
 a=rows(6)
 open('rows.txt','w').writelines(f'{x:032x}\n' for x in a)
