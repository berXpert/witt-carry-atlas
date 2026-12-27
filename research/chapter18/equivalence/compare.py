"""All comparisons and worst-case query costs, using the original parameter."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, permutations
from population import contact, population

if not __debug__:
    raise RuntimeError("enable assertions")

words=population()
rows=sorted(words)
names=["s"]+[f"g{i}" for i in range(162,243)]+[f"E{i}" for i in range(378,405)]+["last"]
active=tuple(i for i in range(109) if any(r[i] for r in rows))
four=(1,55,73,82)
assert set(four)<set(active)


def label(indices):
    return ",".join(names[i] for i in indices) or "-"


def project(r,indices):
    return "".join(str(r[i]) for i in indices)


print("support",label(active))
measure={
    "four": [project(r,four) for r in rows],
    "plus": [project(r,(0,*four)) for r in rows],
    "oriented": [project(r,active[1:]) for r in rows],
    "full": [project(r,active) for r in rows],
    "trigger": [r[0] for r in rows],
    "J": [contact(r)[0] for r in rows],
    "signed": [contact(r) for r in rows],
    "last": [r[-1] for r in rows],
    "joint": [(*contact(r),r[-1]) for r in rows],
}
print("classes",[(k,len(set(v))) for k,v in measure.items()])
ids=tuple(range(len(rows)))


def partition(arr,which):
    parts=defaultdict(list)
    for i in which:
        parts[arr[i]].append(i)
    return [tuple(v) for v in parts.values()]


print("implication source target ambiguous-classes [word value word value]")
for x,y in permutations(measure,2):
    bad=[]
    for p in partition(measure[x],ids):
        parts=partition(measure[y],p)
        if len(parts)>1:
            bad.append([part[0] for part in parts[:2]])
    print(x,y,len(bad),*(v for i in bad[:1] for j in i for v in (words[rows[j]],measure[y][j])))

print("four s distinct-full J,c,b")
for p in partition(measure["four"],ids):
    for q in partition(measure["trigger"],p):
        print(measure["four"][q[0]],measure["trigger"][q[0]],len(partition(measure["full"],q)),
              *sorted({",".join(map(str,measure["joint"][i])) for i in q}))


def costs(target,pool,given=()):
    values=measure[target]
    def done(p):
        return all(values[i]==values[p[0]] for i in p)
    for n in range(len(pool)+1):
        fixed=[]
        for subset in combinations(pool,n):
            if all(done(p) for p in partition([project(r,given+subset) for r in rows],ids)):
                fixed.append(label(subset))
        if fixed:
            break
    if not fixed:
        print(target,"impossible")
        return

    @lru_cache(None)
    def tree(p):
        if done(p):
            return 0,-1
        choices=[]
        for i in pool:
            parts=partition([r[i] for r in rows],p)
            if len(parts)>1:
                depth=1+max(tree(q)[0] for q in parts)
                choices.append((depth,i))
        return min(choices,key=lambda pair:(pair[0],names[pair[1]]))
    starts=partition([project(r,given) for r in rows],ids)
    d=max(tree(p)[0] for p in starts)
    def recipe(p):
        _,idx=tree(p)
        if idx==-1:
            return str(values[p[0]])
        children=partition([r[idx] for r in rows],p)
        return names[idx]+"{"+", ".join(str(rows[q[0]][idx])+":"+recipe(q) for q in children)+"}"
    assert d<=n
    print(target,"fixed",n,*fixed,"adaptive",d)
    if target=="signed" and pool==active[1:] and not given:
        print("tree",recipe(ids))


for pool in (four,(0,*four),active[1:],active):
    print("pool",label(pool))
    for target in ("J","signed","last","joint","oriented","full"):
        costs(target,pool)
core=(1,55,79,82,100)
print("signed fixed core only")
costs("signed",core)
for given in (four,(0,*four)):
    pool=tuple(i for i in active if i not in given)
    print("additional after",label(given))
    for target in ("J","signed","oriented"):
        costs(target,pool,given)
print("extra pair only")
costs("oriented",(79,100),four)
for p in partition(measure["four"],ids):
    if len(partition(measure["oriented"],p))>1:
        valid=[names[i] for i in active[1:] if i not in four
               if all(len(partition(measure["oriented"],q))==1
                      for q in partition([r[i] for r in rows],p))]
        assert valid
        print(measure["four"][p[0]],*valid)
print("full J coefficient last representative")
for i,r in enumerate(rows):
    print(measure["full"][i],*measure["joint"][i],words[r])
