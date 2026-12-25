from pathlib import Path
from collections import Counter
import subprocess
import sys

root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'predict'))
from candidates import bound,neg,load

table=load(sys.argv[1],13)
dfa=[list(map(int,l.split()[2:5])) for l in (root/'language/cover.dfa.txt').read_text().splitlines()[1:]]
def state(w):
    a=0
    for c in w[3:]:
        a=dfa[a][int(c)]
    return a

def regular(v):
    d,e,*_=table[v]
    return e>=2*d and all(bound(table,v,j)>=m*d for j,m in enumerate((6,9,18)))

jobs={}
eligible=[]
for line in (root/'cover/frozen.txt').read_text().splitlines():
    w,g=line.split()
    if '0' in w[13:]:continue
    if not all(regular(x) for x in (w[:13],neg(w[:13]))):continue
    eligible.append((w,g))
    for x in (w,neg(w)):jobs.setdefault(x[:13],set()).add(x[13:])
request=''.join(f"{v} {table[v][0]} {''.join(sorted(z))}\n" for v,z in jobs.items())
out=subprocess.check_output([sys.argv[2]],input=request,text=True)
forecast={k:tuple(map(int,t)) for k,*t in map(str.split,out.splitlines())}
tot=Counter()
states=Counter()
actual={s.split()[0]:s.split() for s in (root/'cover/results.txt').read_text().splitlines()}
for w,g in eligible:
    _,group,result,_,d,e,*t=actual[w]
    assert group==g
    orders=forecast[w]+forecast[neg(w)]
    depth=table[w[:13]][0]
    assert int(d)==int(e)==9*depth
    assert tuple(min(int(i),24*depth) for i in t)==orders,(w,t,orders)
    if max(orders)==24*depth:print("capped",w,orders)
    assert min(max(orders[:2]),max(orders[2:]))<24*depth
    fail=orders[:2]!=orders[2:][::-1]
    tot[(g,result,fail)]+=1
    states[(state(w[:13]),g=='control',fail)]+=1
print(len(eligible),len(jobs)//2)
print(sorted(tot.items()))
print(sorted(states.items()))
