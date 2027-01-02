import sys,numpy as np,math
sys.path.insert(0,"g")
import certificate as ce,continuation as co
rows=[{} for _ in range(12224)]
for l in open("edges.txt"):
 i,w,*u=l.split()
 rows[int(i)][w]=set(map(int,u))
G=set(open("passed").read().split())
T={'11122':9,'11222':9,'22111':8,'22211':8,'12201':38,'12202':41,'21101':17,'21102':21}
for p in open("padded").read().split():
 if p[-12:] not in G:continue
 for end,u in T.items():
  assert rows[0][p+end]=={u}
  rows[0].setdefault(p[-12:]+end,set()).add(u)
  if len(p)>12 and 0 in rows[0].get("0",[]):del rows[0][p+end]
for line in open("added"):
 i,w,j=line.split();rows[int(i)].setdefault(w,set()).add(int(j))
from promote import L
for w in L:rows[0].setdefault(w[:-1],set()).add(10-int(w[-1]))
from boost import B
for w in B:rows[0].setdefault(w[:-1],set()).add(10-int(w[-1]))
from patch19 import OK
for w in OK:rows[0].setdefault(w[:-1],set()).add(10-int(w[-1]))
from add48 import F48
for w in F48:rows[0].setdefault(w[:-1],set()).add(10-int(w[-1]))
from group704 import W
assert len(W)==704
for w in W:rows[0].setdefault(w[:-1],set()).add(10-int(w[-1]))
from certify416 import ok
for w in ok:rows[0].setdefault(w[:-1],set()).add(10-int(w[-1]))
exec(open("boundary.py").read())
exec(open("glue192.py").read())
exec(open("add624.py").read())
exec(open("add272.py").read())
exec(open("add184.py").read())
exec(open("route112.py").read())
import inspect
exec(inspect.getsource(co.digit_graph).replace("return len(trie), result","return subsets,result"))
S,raw=digit_graph(rows)
T={i for i,s in enumerate(S) if 0 in s}
for k in range(10):
 if len(T)==len(raw):break
 T.update({i for i,r in enumerate(raw) if any(j in T for j in r)})
print("return",k,flush=True)
assert len(T)==len(raw)
del S,T
print("raw",len(raw),flush=True)
D=ce.minimize(raw)
print(len(D),sum(ce.walk(D,w)<0 for w in open("gaps18").read().split()),flush=True)
np.save("new112.npy",D)
ce.growth(D,(1,1,1),"0.99997312004")
