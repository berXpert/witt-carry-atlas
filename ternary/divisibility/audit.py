from collections import Counter
G=[tuple(map(int,l.split())) for l in open('pairs243.txt')]
def step(i,w):
 for b in w:i=G[i][2+int(b)]
 return i
def p(i):return G[i][:2]
U={j for d,e,z,b,c in G for j in (b,c)}
all0={0}
while G[max(all0)][2] not in all0:all0.add(G[max(all0)][2])
assert all(p(i)[0]==1 for i in all0) and all(G[i][2] in all0 for i in all0)
seen={0}
for i,(_,_,z,b,c) in enumerate(G):
 assert i in seen
 seen.update((z,b,c))
assert seen==set(range(len(G)))
print('graph size',len(G))
eq={i for i in U if p(i)[0]==p(i)[1]<=243}
H=sorted({p(i)[0] for i in eq})
print('equal orders',H)
unknown={i for i in eq if p(G[i][2])[0]>243}
assert all(2*p(G[i][2])[0]<3*p(i)[0] for i in eq-unknown)
print('equal vertices, overflow vertices',len(eq),len(unknown))
def backwards(target):
 return {(i,str(k)) for i,(_,_,z,b,c) in enumerate(G)for k,j in enumerate([z,b,c]) if j in target}
paths={(i,'') for i in unknown}
for _ in range(5):
 assert all(i!=0 for i,w in paths)
 paths={(j,b+w) for i,w in paths for j,b in backwards({i})}
assert all(w in ('01011','02022') and p(step(i,w))[0]==12*p(i)[0] for i,w in paths)
one=set()
many=set()
for i,w in paths:
 assert i not in all0
 m,n=p(i)
 if i in U:
  assert 3*m<=2*n and n<=243
  one.add((m,n))
  if n==2*m:
   r=p(step(i,'0'+w[1]*2+'0'))[0]
   assert r<8*m
 if any(z==i for d,e,z,b,c in G):
  cur={j for j,(_,_,z,_,_) in enumerate(G) if z==i}
  total=set()
  while cur:
   total.update(cur)
   cur={j for j,(_,_,z,_,_) in enumerate(G)if z in cur}-total
  assert not (total & all0)
  for j in total&U:
   assert p(j)[0]==m and p(j)[1]*5>=6*m
   many.add(p(j))
print('one gap',sorted(one),'longer gaps',sorted(many))
print('maximum known rise', max((p(G[i][2])[0]/p(i)[0],p(i)[0],p(G[i][2])[0])for i in eq-unknown))
print('possible ties with p<=100',sorted({p(i)[0]for i in U if p(i)[1]==2*p(i)[0] and p(i)[0]<=100}))
assert min(d for i in U for d,e,*_ in [G[i]] if d>81 and e==2*d)==84
print('first possible unresolved h',3*84)
