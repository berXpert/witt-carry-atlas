"""Separate entire affine actions, then a single common input."""
from pathlib import Path
from functools import lru_cache
exec(Path('action45.py').read_text().split('for j in range(1,15)')[0])

# A slot is a digit X + 3Y. Slot one is least significant.
@lru_cache(250000)
def image(s,w,u):
    if not s:return u
    p=s[-1]
    a=image(s[:-1],(w+p)%3,u)
    h=p-w
    v=0
    for i in range(len(s)+1):
        x=a%3
        y=(a//3+p*x)%3
        v+=((x+h)%3+3*y)*9**i
        h=p*x+bool(w)*y
        a//=9
    return v

def separates(groups,m,probes):
    mod=9**m
    for w,ss in groups:
        seen=set()
        for s in ss:
            key=tuple(image(s,w,u)%mod for u in probes)
            if key in seen:return False
            seen.add(key)
    return True

for j in range(13,21):
    groups=[(states[t][0],list(words(1<<t,j))) for t in range(0,48,4)]
    groups.sort(key=lambda g:-len(g[1]))
    m=next(m for m in range(1,j+1) if separates(groups,m,(0,1,3)))
    good=[u for u in range(9) if separates(groups,m,(u,))]
    print(j,sum(len(ss) for _,ss in groups),m,good,flush=True)

# A collision persists on all completions of r slots exactly when
# the two linear parts agree modulo the slot variable to power m-r.
# Group by the latter AND by the affine translation through m-r.
def probe(groups,m):
    from collections import defaultdict
    def digits(n):
        return bytes(n//3**i%3 for i in range(2*m))
    table=[]
    for w,ss in groups:
        group=[]
        for s in ss:
            a,b,c=(digits(image(s,w,u)) for u in (0,1,3))
            group.append((a,bytes((y-x)%3 for x,y in zip(a,b)),bytes((y-x)%3 for x,y in zip(a,c))))
        table.append(group)
    @lru_cache(None)
    def buckets(r):
        k=2*(m-r)
        bins=[]
        for group in table:
            pool=defaultdict(list)
            for a,b,c in group:pool[a[:k],b[:k],c[:k]].append((a,b,c))
            bins.extend(rows for rows in pool.values() if len(rows)>1)
        return bins
    def good(u):
        for group in buckets(len(u)):
            seen=set()
            for a,b,c in group:
                v=list(a)
                for i,t in enumerate(u):
                    if not t:continue
                    for j in range(2*(m-i)):
                        v[j+2*i]+=t%3*b[j]+t//3*c[j]
                key=bytes(x%3 for x in v)
                if key in seen:return False
                seen.add(key)
        return True
    rejected=Counter()
    def search(u):
        if not good(u):
            rejected[len(u)]+=1
            return
        if len(u)==m:return u
        for t in range(9):
            w=search(u+(t,))
            if w is not None:return w
    print('possible heads',m,[t for t in range(9) if good((t,))],flush=True)
    ans=search(())
    print('common',m,ans,sorted(rejected.items()),flush=True)
    if ans is None:assert sum(n*9**(m-i) for i,n in rejected.items())==9**m
    return ans

if probe(groups,m) is None:
    assert probe(groups,m+1) is not None

from itertools import combinations
print('pairs',next((a,b) for a,b in combinations(range(9),2) if separates(groups,m,(a,b))))
