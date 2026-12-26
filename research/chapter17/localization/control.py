"""First differing digits and equal-depth controls, then sensitivity at length 16."""
from pathlib import Path
from collections import Counter
from predict import family

D=Path(__file__).resolve().parents[1]
edges=(D/'twelve/witnesses.tsv').read_text().splitlines()[1:]
ends=set()
changes=Counter()
def residue(w):
    return (int(w[3])-sum(map(int,w[4::2])))%3
with open('ledger.tsv','w') as f:
    print('first','second','seed','first_digit','beta1','beta2','differences',sep='\t',file=f)
    for line in edges:
        u,v,_,_,delta=line.split()
        ends.update((u,v))
        assert u[:4]==v[:4] and bool(residue(u))!=bool(residue(v))
        k=next(i for i,(x,y) in enumerate(zip(u,v),1) if x!=y)
        print(u,v,u[:4],k,residue(u),residue(v),delta,sep='\t',file=f)
        changes[k]+=1
print('first differing digit',sorted(changes.items()))
C=Counter()
indices={int(w,3) for w in ends}
for i,line in enumerate(open('atlas12')):
    d,e,p,q=map(int,line.split())
    if d!=648:continue
    w=''.join(str(i//3**j%3) for j in range(11,-1,-1))
    group='outside' if w[:3] not in ('120','210') or '0' in w[3:] else 'inside'
    if i in indices:
        assert group=='inside'
        group='endpoint'
    C[group,p!=q]+=1
print('depth 648',sorted(C.items()))
assert C['outside',True]==3968 and C['endpoint',False]+C['endpoint',True]==80
a={w:s for w,g,s in family(10,16)}
E=[line.split()[:2] for line in open('pred16-8892')]
L=[(x,y,[i for i in range(8893) if a[x][i]!=a[y][i]]) for x,y in E]
print('degree surviving_pairs endpoints')
for i in range(8892,8911):
    if i>8892:
        L=[(x,y,t+[i] if a[x][i]!=a[y][i] else t) for x,y,t in L]
        L=[entry for entry in L if len(entry[2])<=3]
    print(i,len(L),len({w for u,v,t in L for w in (u,v)}))
assert [(x,y) for x,y,t in L]==[tuple(line.split()[:2]) for line in open('pred16-8910')]

# Which individual degrees are indispensable to preserve exactly this pair set?
from itertools import combinations
survivors={(x,y) for x,y,t in L}
dist={(x,y):len(s.split(',')) for x,y,s in map(str.split,open('pred16-8892'))}
constraints=[]
for x,y in E:
    if (x,y) in survivors:continue
    mask=sum(1<<(i-8893) for i in range(8893,8911) if a[x][i]!=a[y][i])
    constraints.append((mask,4-dist[x,y]))
assert all(m.bit_count()>=r for m,r in constraints)
forced=0
for m,r in constraints:
    if m.bit_count()==r:forced|=m
print('forced degrees',*[8893+i for i in range(18) if forced>>i&1])
for size in range(19):
    solutions=[]
    for subset in combinations([i for i in range(18) if not forced>>i&1],size):
        mask=forced+sum(1<<i for i in subset)
        if all((m&mask).bit_count()>=r for m,r in constraints):
            solutions.append(tuple(8893+i for i in range(18) if mask>>i&1))
    if solutions:
        print('minimum schedules',len(solutions),'first',solutions[0])
        break
