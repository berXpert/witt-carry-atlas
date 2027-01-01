from collections import Counter
from itertools import product
h='1'+'2211'*46+'2112'*35
def H(n,a):return '1'+'2211'*(n-a)+'2112'*a
def transition(word,b,x,y):
 k=11;M=(1<<k)-1
 def add(u,v):
  a,b=u;c,d=v
  r=M^(a|b);s=M^(c|d)
  return (a&s)|(r&c)|(b&d),(b&s)|(r&d)|(a&c)
 def mul(u,q):return (u,u[::-1],(0,0))[q%3-1]
 for j in range(0,len(word),2):
  a,c=int(word[j]),int(word[j+1])
  if a==b:assert y!=(0,0)
  b=(b-a)%3
  f=tuple((u<<1)&M for u in add(mul(x,a-c*b*b),mul(y,c*b)))
  x,y=add(x,f),add(y,mul(f,b))
 return b,x,y
s=(1,(1,0),(0,0))
samples=[H(27,8),H(81,8),h,H(81,62),H(243,116)]
for n in range(81):
 l={transition(w[1:],*s) for w in samples}
 assert len(l)==1
 r={transition(w+'1',*next(iter(l))) for w in samples}
 assert len(r)==1
 s=next(iter(r))
assert s==(1,(1,0),(0,0))
print('Matched all phases')
