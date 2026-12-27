"""Transport joint jets while choosing only the least child in each orbit."""
from collections import defaultdict,Counter
from functools import lru_cache
from math import comb
from pathlib import Path
from itertools import product
from runpy import run_path
import sys

if not __debug__:
    raise RuntimeError("enable assertions")
root=Path(__file__).resolve().parents[1]


def power(i):
    return 1 if i%3 else 3*power(i//3)


@lru_cache(None)
def moves(base,h):
    end=1244 if base==1134 else 414
    return [(i-base,i+j*h-base,comb(i,j)%3,j%2)
            for i in range(base,end+1) for j in range(1,(end-i)//h+1)
            if comb(i,j)%3]


def step(x,base,h,c):
    if not c:return x
    y=bytearray(x)
    for i,j,t,k in moves(base,h):
        if x[i]:
            y[j]=(y[j]+x[i]*t*(c if k else 1))%3
    return bytes(y)


def negative(x):
    return bytes(t*(-1)**i%3 for i,t in enumerate(x))


def width(x,base):
    return max([(len(x)-1-i)//power(base+i) for i,a in enumerate(x) if a] or [0])


def align(e,ys):
    support=[(i,power(1134+i)) for i,c in enumerate(e) if c]
    def limit(h):
        return min([i+k*h for i,k in support]+[111])
    r=width(e,1134)
    choices=defaultdict(set)
    choices[e].update(ys)
    choices[negative(e)].update(negative(y) for y in ys)
    for h in range(1,r+1):
        tr=[(x,step(x,1134,h,c),c) for x in choices for c in range(3)]
        end=limit(h+1)
        best=min(z[:end] for x,z,c in tr)
        nxt=defaultdict(set)
        for x,z,c in tr:
            if z[:end]==best:
                nxt[z].update(step(y,324,h,c) for y in choices[x])
        choices=nxt
    key=min(choices)
    return key,choices[key],r+1


def extend(y,h):
    # Emit a prefix p denoting all vectors of length 91 starting with p.
    terms=sorted((i+h*power(324+i),power(324+i)) for i,c in enumerate(y) if c)
    if terms[0][0]>=91:
        yield y
    elif terms[0][1]==1 and terms[0][0]<terms[1][0]:
        yield y[:terms[0][0]]
    else:
        for v in {step(y,324,h,c) for c in range(3)}:
            yield from extend(v,h+1)


def clean(prefixes):
    out=set()
    for p in sorted(prefixes,key=len):
        if not any(p[:i] in out for i in range(81,len(p))):
            assert len(p)>=81
            out.add(p)
    return out


def dimensions(ps):
    points=sum(3**(91-len(p)) for p in ps)
    k=min(map(len,ps))
    ref=min(ps)
    basis={}
    for p in sorted(ps):
        assert p[:81]==ref[:81]
        a=[(x-y)%3 for x,y in zip(p[81:k],ref[81:k])]
        for i,c in enumerate(a):
            if not c:continue
            if i not in basis:
                basis[i]=[c*x%3 for x in a]
                break
            a[:]=[(x-c*y)%3 for x,y in zip(a,basis[i])]
    return points,len(basis)+91-k


def predict():
    r=run_path(str(root/"realize/predict.py"))
    records=defaultdict(set)
    cache=set()
    for _,A,B in r["collect"]():
        if (A,B) in cache: continue
        cache.add((A,B))
        for a,b in product((1,2),repeat=2):
            U,V,_=r["extend"](A,B,27,a,b)
            for c,d in product((1,2),repeat=2):
                X,W,Y=r["extend"](U,V,81,c,d)
                if not Y[0]:continue
                s=Y[0]
                E=bytes((s*u-v)%3 for u,v in zip(W,r["mul"](X,X,273)))
                assert not any(E[:162])
                assert {i for i,x in enumerate(X[:243]) if x}<={0,162,216,234,240,242}
                a0=str(s)+"".join(str(s*X[i]%3) for i in (0,162,216,234,240,242))
                records[a0,E[162:]].add(Y[:91])
    assert len(records)==6374
    return records


def data(path):
    records=defaultdict(set)
    with open(path) as f:
        for n,line in enumerate(f,1):
            w,s,*r=line.split()
            a=s+"".join(r[:6])
            e=bytes(map(int,r[7]))
            y=bytes(map(int,r[8]))
            records[(a,e)].add(y)
    assert n==178752 and len(records)==6374
    return records


def classify(raw):
    groups=defaultdict(list)
    for (a,e),ys in sorted(raw.items()):
        v,values,h=align(e,ys)
        ps=clean({p for y in values for p in extend(y,h)})
        groups[a,v].append((e,len(ys),ps))
    assert len(groups)==684
    return groups


def sparse(e):
    return ",".join(str(i)+"="+str(c) for i,c in enumerate(e,1134) if c) or "-"


def labels(groups):
    tallies=Counter()
    alone=Counter()
    total=Counter()
    classified=Counter()
    rowlist=[]
    # Check the canonical child keys against the prior orbit list.
    previous=(root/"orbits/expected.txt").read_text().split("representative\n")[1]
    keys={("".join(line.split()[:7]),line.split()[7]) for line in previous.splitlines()}
    assert keys=={(s,sparse(e)) for s,e in groups}
    for (a,v),parts in sorted(groups.items()):
        single=True
        for e,r,ps in parts:
            n,k=dimensions(ps)
            single&=n==3**k
            alone[r,n==3**k]+=1
        ps=clean(set().union(*(p for e,r,p in parts)))
        n,k=dimensions(ps)
        total[n,k]+=1
        tallies[len(parts)>1,single,n==3**k]+=1
        classified[n==3**k]+=len(parts)
        for e,r,component in parts:
            u,h=dimensions(component)
            rowlist.append((a,sparse(e),sparse(v),r,u,h,len(parts),n,k,int(n==3**k)))
        if a=="1100000" and sparse(v)=="1217=1":
            assert len(parts)==12 and all(r==len(t)==1 for e,r,t in parts)
            assert ps=={bytes([1])+bytes(80)+bytes([q,0,2])+bytes(7) for q in (0,2)}
        if a=="1210000" and sparse(v)=="1236=2":
            assert len(parts)==1 and parts[0][1]==1
            assert ps=={bytes([1])+bytes(53)+bytes([1])+bytes(26)+
                        bytes([q])+bytes(8)+bytes([1]) for q in (1,2)}
    print("merged all_parts_affine union_affine orbits")
    for key,val in sorted(tallies.items()):print(*key,val)
    print("original_size part_affine count")
    for key,val in sorted(alone.items()):print(*key,val)
    print("union_size affine_span count")
    for key,val in sorted(total.items()):print(*key,val)
    print("raw keys by union affineness",sorted(classified.items()))
    print("low raw_E canonical_E raw_n part_n part_dim parts n dim affine")
    for row in rowlist:print(*row)


if __name__=="__main__":
    labels(classify(data(sys.argv[1]) if len(sys.argv)>1 else predict()))
