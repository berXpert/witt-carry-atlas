"""Exact worst-case depths, using finite lower bounds and guarded policies."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import comb
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
lines=Path(__file__).with_name("rows.txt").read_text().splitlines()
names=lines[2].split()[:17]
degree=[int(n[1:]) for n in names[6:]]+[412]
late=(405,407,411)
data=[]
words=[]
for line in lines[3:]:
    key,b,j,c,w=line.split()
    r=tuple(map(int,key))
    v=next((d for d,a in zip(degree,r[6:]) if a),412)
    data.append((r,v,(int(b),int(j),int(c))))
    words.append(w)
print("raw orders",sorted(Counter(v for r,v,x in data).items()))
assert {v for r,v,x in data}=={378,396,402,405,407,411,412}
reduced=sorted(set((r[:10]+tuple(int(v==i) for i in late),v,x) for r,v,x in data))
assert len(reduced)==161


def negate(r):
    return r[:6]+tuple((-a if d%2 else a)%3 for d,a in zip(degree,r[6:]))


both=sorted(set(data)|{(negate(r),v,x) for r,v,x in data})
print("including -t",len(both))
print("degree word exponent-of-added-term original changed")
for z in range(405,412):
    h=z-404
    for w,(r,v,x) in zip(words,data):
        shifted=sum(c*comb(n,(z-n)//h) for c,n in zip(r[6:],degree)
                    if n<=z and not (z-n)%h)%3
        if not r[names.index("E"+str(z))] and shifted:
            print(z,w,1+h,0,shifted)
            break
    else:
        raise AssertionError("missing witness")

classes=defaultdict(set)
for r,v,x in data:
    classes[r[:10]].add((v,x[0]))
print("low key -> (order,digit) if order ambiguous")
for row,out in sorted(classes.items()):
    if len(out)>1:
        print("".join(map(str,row)),*sorted(out))

# A later test is unconstrained when E has already started.
lookup={}
for r,v,x in data:
    for vals in product(*[(int(v==i),) if v>=i else (0,1) for i in late]):
        key=r[:5]+r[6:8]+vals
        assert lookup.setdefault(key,(v,x))==(v,x)
print("fixed relaxed lookup size",len(lookup))


def bits(x):
    return bin(x).count("1")


@lru_cache(None)
def tails(e):
    # Close under -t and t+t^(h+1), 1<=h<=7, truncating after 411.
    queue=[e]
    seen={e}
    for a in queue:
        for b in images(a):
            if b not in seen:
                seen.add(b)
                queue.append(b)
    return tuple(a[4:] for a in queue)


@lru_cache(None)
def images(e):
    out=[tuple((-a if n%2 else a)%3 for n,a in zip(degree,e))]
    for h in range(1,8):
        b=list(e)
        for i,n in enumerate(degree[:-1]):
            for k in range(1,(411-n)//h+1):
                c=comb(n,k)%3
                if c:
                    j=degree.index(n+k*h)
                    b[j]=(b[j]+e[i]*c)%3
        out.append(tuple(b))
    return out


def exact(candidates,target):
    for key in candidates:
        cols=[names.index(t) for t in key.split(",")]
        updates=range(10,17)
        assert set(cols).difference(range(10))<=set(updates)
        known={}
        def good():
            for r,v,x in data:
                answer={"digit":x[0],"joint":x,"all":(x,v)}[target]
                u=tuple(r[i] for i in cols if i<10)
                for a in tails(r[6:]):
                    k=u+tuple(a[j] for j,i in enumerate(updates) if i in cols)
                    if known.setdefault(k,answer)!=answer:
                        return False
            return True
        if good():
            yield key


def solve(source,mode,target,policy=False):
    guarded=mode=="guarded"
    n=len(source)
    width=len(source[0][0])
    labels=names[:10]+["E"+str(j) for j in late] if guarded else names
    def decode(row):
        r,v,x=row
        return {"order":v,"digit":x[0],"joint":x,"all":(x,v)}[target]
    def mask(pred):
        return sum((1<<j) for j,r in enumerate(source) if pred(r))
    outputs={}
    for i,row in enumerate(source):
        answer=decode(row)
        outputs[answer]=outputs.get(answer,0)|(1<<i)
    answers=[outputs[decode(r)] for r in source]
    universe=(1<<n)-1
    partitions=[]
    for i in range(width):
        partitions.append([mask(lambda t:t[0][i]==a) for a in range(3)])
    if not guarded:
        differences=set()
        for j,(a,v,x) in enumerate(source):
            for k in range(j):
                if answers[j]==answers[k]:
                    continue
                b=source[k][0]
                differences.add(sum(1<<i for i in range(width) if a[i]!=b[i]))
        constraints=[]
        for m in sorted(differences,key=bits):
            if all((x&m)!=x for x in constraints):
                constraints.append(m)
        for d in range(width+1):
            fixed=[]
            for cols in combinations(range(width),d):
                m=sum(1<<i for i in cols)
                if all(m&x for x in constraints):
                    fixed.append(",".join(labels[i] for i in cols))
            if fixed:
                break
        print(mode,target,"fixed",d,"count",len(fixed),"example",fixed[0])
        if mode=="plus-minus" and target!="order":
            print("every substitution",target,*exact(fixed,target))
    blockers=[0]*width
    if guarded:
        for i,j in enumerate(late):
            blockers[10+i]=mask(lambda t:t[1]<j)

    @lru_cache(None)
    def tree(p,d):
        j=(p&-p).bit_length()-1
        if p&answers[j]==p:
            return -1
        if d<=0:
            return None
        choices=[]
        for i,parts in enumerate(partitions):
            if p&blockers[i]:
                continue
            groups=sorted([p&q for q in parts if p&q],key=bits,reverse=True)
            if len(groups)>1:
                choices.append((bits(groups[0]),i,groups))
        for _,i,groups in sorted(choices):
            if all(tree(g,d-1) is not None for g in groups):
                return i
        return None

    def depth(p):
        return next(d for d in range(width+1) if tree(p,d) is not None)
    cost=depth(universe)
    low=defaultdict(int)
    for j,(r,v,x) in enumerate(source):
        low[r[:10]]|=1<<j
    print(mode,target,"adaptive",cost,"additional after low",max(map(depth,low.values())))
    if policy:
        def recipe(p,d):
            i=tree(p,d)
            if i==-1:
                return str(decode(source[(p&-p).bit_length()-1]))
            return labels[i]+"{"+",".join(str(j)+":"+recipe(p&q,d-1)
                     for j,q in enumerate(partitions[i]) if p&q)+"}"
        print(recipe(universe,cost))
    tree.cache_clear()


for source,mode in [(data,"original"),(both,"plus-minus"),(reduced,"guarded")]:
    for target in ("order","digit","joint","all"):
        solve(source,mode,target,mode=="guarded" and target in ("joint","all"))
print("distinct discrepancy jets",images.cache_info().currsize)
