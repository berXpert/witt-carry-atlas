from cover import group,canonical,read,jets,reverse,sys,Counter
from itertools import combinations
S=group(sys.argv[1],11)
assert len(S)==28 and all(set(v)=={1,2} for v in S.values())
keys=set()
cache={}
counts=Counter()
for w,b,X,U,Y in read(sys.argv[1]):
    if not X[154]:continue
    if next(i for i,v in enumerate(X) if v and i%3)!=154:continue
    raw=(X[:254],U[:144],Y)
    if raw not in cache:
        p=[]
        for j in (1,2):
            key=canonical(*jets(X,U,Y,b,j))
            u=min(key,reverse(key))
            if u not in S:
                p.append(j)
                keys.add(u)
        cache[raw]=p
    for j in cache[raw]:
        assert w in ("122210","122220","211110","211120")
        print(w,b,j,flush=True)
        counts[b,j]+=1
print(counts,len(cache))

assert len(keys)==4 and sum(counts.values())==16
D={key:key in keys for key in set(S)|keys if key[0]==14086}
for n in range(1,4):
    for I in combinations(sorted({i for k,e,r in D for i,t in r}),n):
        F={}
        for (k,e,r),v in D.items():
            t=tuple(dict(r).get(i,0) for i in I)
            if F.setdefault(t,v)!=v:break
        else:
            print(I,sorted(F.items()))
            break
    else:continue
    break
