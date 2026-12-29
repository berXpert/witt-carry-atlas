"""S1 checks the comparison on published state models, with no ghost search."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
from runpy import run_path
import ast

root = Path(__file__).resolve().parents[1]
decode = run_path(str(root / 'contact-class/k11/parent.py'))['decode']
source = (root / 'duality/review7/child.py').read_text()
defs = {f.name:f for f in ast.parse(source).body if isinstance(f,ast.FunctionDef)}
def function(name):
    scope = {}
    exec(ast.get_source_segment(source, defs[name]), scope)
    return scope[name]
q12, q256 = map(function, ('q12','q256'))
parents = {(2,2):'1211111121222', (2,1):'1211112121222',
           (1,1):'2122221212111', (1,2):'2122222212111'}
for x,tau in parents:
    assert decode(x,tau,'')[1] == tau

# For z >= 257 both published maps are constant.
states = {(x,tau,q256(z)) for x,tau in parents for z in range(258)}
assert all(q12(q256(z))==q12(z) for z in range(258))
groups = defaultdict(set)
for x,tau,z in states:
    q = q12(z)
    labeled = (x,tau,q)
    orbit = (x if q<3 else 0,tau,q)
    future = (x,tau)
    assert (future[0],orbit[1],orbit[2])==labeled
    groups['labeled'].add(labeled)
    groups['orbit'].add(orbit)
    groups['future'].add(future)
    groups['joint'].add((orbit,future))
assert [len(states)]+[len(groups[k]) for k in ('labeled','orbit','future','joint')]==[1024,48,30,4,48]
for name in sorted(groups):print(name,len(groups[name]))
sizes = Counter((x,tau,q12(z)) for x,tau,z in states)
assert Counter(sizes.values())=={1:32,2:12,242:4}
assert 10962%27==0 and 10962%81!=0
print('labeled fiber sizes and frequencies',sorted(Counter(sizes.values()).items()))
print('strict contact fiber sizes',sorted(Counter((x,tau) for x,tau,z in states).values()))
assert len({(x,tau) for x,tau,z in states if q12(z)==3 and tau==1})==2
assert q12(5)==q12(6) and q256(5)!=q256(6)

signatures = {a:[] for a in parents}
for n in range(1,7):
    types = Counter()
    for word in product('12',repeat=2*n):
        t = ''.join(word)
        outputs = [decode(x,tau,t) for x,tau in parents]
        for a,v in zip(parents,outputs):signatures[a].append(v)
        types[len(set(outputs))]+=1
    count=len(set(map(tuple, signatures.values())))
    print('pairs',n,'cumulative',count,'single-suffix classes',sorted(types.items()))
    assert max(types)<4
    assert count==(2 if n<4 else 4)
assert len({tuple(decode(x,tau,s) for s in ('11211221','22122112')) for x,tau in parents})==4

# Graph boundary and polar annihilator, including the rounded root cut.
for N in range(1,82):
    q=(N+2)//3
    for i in range(N):
        for j in range(q):
            polar=int(i%3==0 and i//3==j)
            assert polar-int(3*j==i)==0
        for b in range(1,6):
            k=i
            for _ in range(b):
                if k%3: k=None;break
                k//=3
            assert (k is None)==bool(i%3**b)
print('dual basis checks through 81, iterates through 5')
