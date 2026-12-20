import re,math
from collections import Counter
def H(l):return (2 if l%2 else 4)*3**((l-1)//2)
def canceled(w):return len(w)%2==0 and (int(w[0])-sum(map(int,w[1::2])))%3==0
def shape(w):
 runs=re.findall('[12]+',w)
 if not any(map(canceled,runs)):return
 a=tuple(map(len,runs))
 if math.prod(map(H,a))<=144:return ''.join(map(str,a))
c=Counter()
with open('cand','w') as out:
 for line in open('suffixes.txt'):
  w,mask=line.split();mask=int(mask)
  if len(w)-w.count('0')!=7 or w.endswith('000'):continue
  f=0
  for j,s in enumerate(['10','10','1','20','2','2']):
   if mask>>j&1 and (a:=shape(s+w)):
    c[a,j]+=1; f+=1<<j
  if f:print(w,f,file=out)
for a in sorted(set(k for k,j in c)):print(a,[c[a,j] for j in range(6)])
print(sum(c.values()))
