from pathlib import Path
from runpy import run_path
from collections import Counter

replay = run_path(str(Path(__file__).resolve().parents[1]/'readings'/'check.py'))
Span = replay['Span']
order = replay['order']
samples = replay['ties']['samples']

def data(n, cap):
    rows = []
    cols = {}
    for w,A,B,P,M in samples(n,cap=cap):
        p,m=order(P),order(M)
        if p==m: continue
        i=len(rows)
        rows.append((P,M))
        for c in [(p,m),('+',p),('-',m)]:
            cols[c]=cols.get(c,0)|(1<<i)
    bands=[Span(),Span()]
    for c,v in cols.items():
        bands[isinstance(c[0],int)].add(v)
    obs=[]
    for k in range(cap):
        obs.append([tuple(sum(1<<i for i,r in enumerate(rows) if r[s][k]==c) for c in (1,2)) for s in (0,1)])
    return bands,obs

def reduce_vec(base,a,b):
    low1=low2=0
    while a|b:
        i=(a|b).bit_length()-1
        if i not in base.pivots:
            flag=1<<i
            low1 |= a&flag
            low2 |= b&flag
            a &= ~flag
            b &= ~flag
            continue
        x,y=base.pivots[i]
        if a>>i: x,y=y,x
        c,z=~(a|b),~(x|y)
        a,b=(a&z)|(x&c)|(b&y),(b&z)|(y&c)|(a&x)
    return low1,low2

def prepare(bands,obs,hot):
    spaces=[]
    for base in bands:
        spaces.append([[reduce_vec(base,*v) for v in ([(x,0) for pair in cols for x in pair] if hot else cols)] for cols in obs])
    return list(zip(*spaces))

def deficit(T,K,delta):
    ranks=[]
    for j in (0,1):
        b=Span()
        for k in K:
            for v in T[k][j]:
                b.add(*v)
        ranks.append(len(b))
    return delta+ranks[1]-ranks[0]

def omit_search(bands,T,limit):
    by_degree={}
    vectors=[]
    for k in range(limit+1):
        tmp=Span()
        for col in T[k][0]:
            old=len(tmp)
            tmp.add(*col)
            if len(tmp)>old:
                by_degree.setdefault(k,[]).append(len(vectors))
                vectors.append(col)
    target=Span()
    for x,y in bands[1].pivots.values():
        target.add(*reduce_vec(bands[0],x,y))
    rhs=len(target)
    # Pack target columns in least significant bits.
    mat=list(target.pivots.values())+vectors
    system=Span()
    for j in range(max((a|b).bit_length() for a,b in mat)):
        system.add(*(sum(((v[s]>>j)&1)<<i for i,v in enumerate(mat)) for s in (0,1)))
    assert min(system.pivots)>=rhs
    free=Span()
    for j in sorted(system.pivots):
        a,b=system.pivots[j]
        c,d=reduce_vec(free,a,b)
        # reduce_vec removes smaller pivots
        free.add(c,d)
    eqs={}
    for k,indices in by_degree.items():
        eqs[k]=[reduce_vec(free,1<<(i+rhs),0) for i in indices]
    keys=sorted(eqs,reverse=True)
    best=[]
    cnt=Counter()
    def solve(start,seen,base):
        nonlocal best
        cnt[len(seen)]+=1
        if len(seen)>len(best):
            best=seen
        if len(seen)+len(keys)-start<=len(best):
            return
        for i in range(start,len(keys)):
            if len(seen)+len(keys)-i<=len(best): break
            k=keys[i]
            nxt=Span()
            nxt.pivots=base.pivots.copy()
            for a,b in eqs[k]:
                nxt.add(a,b)
                if any(j in nxt.pivots for j in range(rhs)):
                    break
            else:
                solve(i+1,seen+[k],nxt)
    solve(0,[],Span())
    keep=sorted(set(keys)-set(best))
    assert deficit(T,keep,rhs)==0
    print("selected",len(keep),"from",keys[-1],limit,"omitted",sorted(best))
    return len(keep)


if __name__=='__main__':
    for n,cap,numeric,indicator in [(5,160,(20,4),(19,4)),
                                    (6,160,(83,71),(38,21)),
                                    (7,314,(313,302),(164,151))]:
        bands,obs=data(n,cap)
        for hot,(limit,minimum) in enumerate((numeric,indicator)):
            T=prepare(bands,obs,hot)
            print(n,'indicators' if hot else 'numeric')
            assert omit_search(bands,T,limit)==minimum
