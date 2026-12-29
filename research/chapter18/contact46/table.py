from classes import classes,sys
from itertools import combinations
G=classes(sys.argv[1])
s=sorted(G.items())
for k in (14087,14092):
    records=[(dict(R),next(iter(d)) if len(d)==1 else 0) for (j,e,R),d in s if j==k]
    for n in range(1,5):
        for inds in combinations(sorted({i for r,b in records for i in r}),n):
            d={}
            for r,b in records:
                key=tuple(r.get(i,0) for i in inds)
                if d.setdefault(key,b)!=b:break
            else:
                print(k,inds,sorted(d.items()))
                break
        else:continue
        break
