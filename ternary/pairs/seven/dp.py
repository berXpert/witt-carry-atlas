from collections import defaultdict
from itertools import product
from functools import lru_cache
from math import prod
f=open('automaton.txt')
root=int(f.readline())
G=[tuple(map(int,line.split())) for line in f]
def H(l):return (2 if l%2 else 4)*3**((l-1)//2) if l else 1
@lru_cache(None)
def go(a):
 if not a:return frozenset({root,G[root][1]})
 S=closed(a[:-1]) if len(a)>1 else go(())
 for i in range(a[-1]):S={G[x][b] for x in S for b in [2,3]}
 return frozenset(S)
@lru_cache(None)
def closed(a):
 S=go(a)
 z=set()
 for x in S:
  x=G[x][1]
  while x not in z:z.add(x);x=G[x][1]
 return frozenset(z)
def compositions(n):
 if n==0: yield ();return
 for i in range(1,n+1):
  for t in compositions(n-i):yield (i,)+t
def ords(a):
 S=closed(a)|go(a)
 return {G[x][0] for x in S}
