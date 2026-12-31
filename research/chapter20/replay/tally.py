import itertools,sys
from fractions import Fraction
from collections import Counter
def read(path):
 d={}
 for row in open(path):
  w,*nums=row.split()
  d[w.strip('-')]=tuple(map(int,nums))
 return d
def scales(v):
 return tuple(Fraction(x,10) if x*t==y*10 else None for x,y,t in zip(v[::2],v[1::2],(18,8,18,8)))
def analyze(d):
 s={w:scales(a) for w,a in d.items()}
 n=max(map(len,d))
 for k in range(1,n+1):
  rows=[v for w,v in s.items() if len(w)==k]
  assert len(rows)==3**k
  print(k,Counter(''.join('+' if x!=None else '-' for x in r) if len(set(r))!=1 else ('scale' if r[0] else 'none') for r in rows))
 for i,j in itertools.combinations(range(4),2):
  w=next((w for w in d if s[w][i]!=s[w][j]),None)
  print(i,j,w,d.get(w),s.get(w))
 for h in range(1,n):
  sets=[set() for _ in range(4)]
  tails=[''.join(a) for a in itertools.product('012',repeat=h)]
  for w in d:
   if len(w)!=n-h:continue
   outputs=[s[w+t] for t in tails]
   for i in range(4):sets[i].add(tuple(x[i] is not None for x in outputs))
  print('prefix length',n-h,'suffix length',h,'distinct decision rows',list(map(len,sets)),len(set.union(*sets)))
if __name__=='__main__':analyze(read(sys.argv[1]))
