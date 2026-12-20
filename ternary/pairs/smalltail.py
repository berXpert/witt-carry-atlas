from itertools import product
from math import prod
from collections import defaultdict
from csv import DictReader
from pathlib import Path
f=open('tail/proof/automaton.txt')
root=int(next(f));G=[tuple(map(int,l.split()))for l in f]
def zeros(S,k):
 for _ in range(k):S={G[x][1]for x in S}
 z=set()
 while S:
    z.update(S);S={G[x][1]for x in S}-z
 return z
def digit(S,k):
 for _ in range(k):S={G[x][b] for x in S for b in (2,3)}
 return S
def forms(n):
 if n==0:yield ();return
 for i in range(1,n+1):
    for s in forms(n-i):yield (i,)+s
def wt(r):
 return prod((2 if i%2 else 4)*3**((i-1)//2)for i in r)
def reach(r,gaps):
 s=zeros({root},0)
 for i,k in enumerate(r):
    if i:s=zeros(s,gaps[i-1])
    s=digit(s,k)
 return {G[x][0] for x in zeros(s,0)}
A=defaultdict(set);over=[]
for r in forms(8):
 if wt(r)>144:continue
 vals=reach(r,[1]*len(r))
 A[wt(r)]|=vals-{244}
 if 244 in vals:over.append(r)
assert over==[(5,1,2)]
for g in ((2,1),(1,2)):
 assert 244 not in reach(over[0],g)
extra=set()
for line in open('shape-check.txt'):
 d=int(line)
 assert d<=270
 if d>243:extra.add(d)
A[144]|=extra
assert sum(1 for _ in open('shape-check.txt'))==136*256*2
for p,z in A.items():
 print(p,sorted(z))
 assert z=={int(row['order']) for row in DictReader(open('tail/spectrum.csv'))if wt(map(int,row['run_lengths']))==p}
