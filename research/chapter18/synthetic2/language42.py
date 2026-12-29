"""Right languages of signed lifts read backwards in normalized first letters."""
from pathlib import Path
from collections import Counter
exec(Path('signed38.py').read_text().split('paths=')[0])

def pred(mask,p):
    return sum(1<<i for i,r in enumerate(rows)
               if any(mask>>j&1 and (states[i][0]-states[j][0])%3==p for j in r))

def classify(keys):
    d={}
    return [d.setdefault(x,len(d)) for x in keys]

masks=[1<<i for i in range(48)]+[0]
edges=[]
for mask in masks:
    e=[]
    for p in units:
        t=pred(mask,p)
        if t not in masks:masks.append(t)
        e.append(masks.index(t))
    edges.append(e)
a=classify(map(bool,masks))
print('subsets',len(masks),'classes',len(set(a)))
while True:
    b=classify((a[i],a[j],a[k]) for i,(j,k) in enumerate(edges))
    if b==a:break
    a=b
    print('classes',len(set(a)))
sink=a[48]
G=[tuple(a[t] for t in edges[a.index(i)]) for i in range(max(a)+1)]
print('start',a[:48],'sink',sink)
for i,e in enumerate(G):print(i,*e)
C=[int(i!=sink) for i in range(len(G))]
for line in Path('image41.txt').read_text().splitlines():
    if line.startswith('universal'):
        _,j,total,lo,hi=line.split()
        C=[C[u]+C[v] for u,v in G]
        r=[C[t] for t in a[:48]]
        assert (sum(r),min(r),max(r))==tuple(map(int,(total,lo,hi)))
print('counts',C)
# Remove the sink. The first twelve states form one cycle with exits.
assert sink==12 and set(a[:48])==set(range(12))
t=0
cycle=[]
for _ in range(12):
    cycle.append(t)
    t=G[t][0]
assert t==0 and len(set(cycle))==12
assert all(u>=12 for i in range(12) for u in G[i][1:])
core=range(13,25)
assert all(u>=12 for i in core for u in G[i])
M=[[G[i].count(j) for j in core] for i in core]
def times(A,B):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
B=M
tr=[0]
poly=[1]
for n in range(1,13):
    tr.append(sum(B[i][i] for i in range(12)))
    z=-sum(c*tr[n-j] for j,c in enumerate(poly))
    assert z%n==0
    poly.append(z//n)
    B=times(B,M)
print('core polynomial',poly)
for n in range(13,100):
    if min(map(min,B))>0:break
    B=times(B,M)
assert min(map(min,B))>0
print('positive power',n)
v=[1]*12
for _ in range(250):
    u=v
    v=[sum(x*y for x,y in zip(r,u)) for r in M]
lo=min(10**12*x//y for x,y in zip(v,u))
hi=max(-(-10**12*x//y) for x,y in zip(v,u))
assert hi-lo==1
print('rate',lo,hi)
# Reach every signed state and normalized low pair from every deficit.
for l in units:
    src=Path('law41.py').read_text().split('for l in units:')[0]
    exec(src)
    cache={}
    full=[s for s,w in low['initial'](seeds,l,6) if live(s)]
    for n in range(3,7):
        full=[t for s in full for pair in low['pairs'] if live(t:=low['advance'](s,pair,cache))]
    for deficit in (1,2,4):
        front={((X[:2],Y[:2]),v,o) for (X,Y),v,o in full
               if 6-max(i for i,c in enumerate(X) if c)==deficit}
        for n in range(6,100):
            if len(front)==432:break
            front={t for s in front for p in low['pairs'] if live(t:=low['advance'](s,p,cache))}
        assert len(front)==432
        print('low pair',l,deficit,n)
