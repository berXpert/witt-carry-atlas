"""Resolve stabilizer components by leading zeros and unit suffix."""
from collections import Counter,defaultdict
from itertools import combinations,product
from pathlib import Path
from runpy import run_path
import sys

root=Path(__file__).resolve().parents[1]
c=run_path(str(root/"fibers13/check.py"))
sparse,dim,clean=(c[k] for k in ("sparse","dimensions","clean"))


def export(path):
    with open(path) as f:
        for i,line in enumerate(f,1):
            w,s,*r=line.split()
            yield len(w)-11,w[-11:],s+"".join(r[:6]),bytes(map(int,r[7])),bytes(map(int,r[8]))
    assert i==178752


def group(rows):
    raw=defaultdict(set)
    for n,w,a,e,y in rows:
        raw[a,e,y].add((n,w))
    assert len(raw)==6918
    groups=defaultdict(dict)
    for (a,e,y),hist in raw.items():
        v,ys,h=c["align"](e,{y})
        ps=clean({p for u in ys for p in c["extend"](u,h)})
        key=min(p.ljust(91,b'\0') for p in ps)
        if a=="1101220" and sparse(v)=="1134=1,1212=2,1215=1":
            assert (y[90]+e[90]-e[84])%3==key[90]
        orbit=groups[a,v].setdefault(key,[ps,set(),set()])
        assert dim(orbit[0])==dim(ps)==dim(clean(orbit[0]|ps))
        orbit[1].update(hist)
        orbit[2].add(e)
    assert len(groups)==684
    return groups


def affine(ps):
    n,k=dim(ps)
    return n==3**k


def union(parts):
    return clean(set().union(*(ps for ps,_,_ in parts)))


def split(parts,func):
    by=defaultdict(list)
    for part in parts:
        for key in {func(n,w) for n,w in part[1]}:
            by[key].append(part)
    return by


def resolved(parts,func):
    return all(affine(union(p)) for p in split(parts,func).values())


def second(a,v,orbits):
    if a!="1101220" or sparse(v)!="1134=1,1212=2,1215=1":return False
    for y,(ps,hist,keys) in orbits.items():
        q=y[90]
        assert q in (1,2) and ps=={y}
        assert [(i,x) for i,x in enumerate(y,324) if x]==[(324,1),(378,1),(396,2),(402,1),(414,q)]
        assert len({n for n,w in hist}) in {78,133}
        assert {w for n,w in hist}=={"212222"+str(3-q)+"1112"}
        assert len(keys)==3
    return True


def classify(groups):
    counts=Counter()
    results=Counter()
    digits=Counter()
    shape=Counter()
    table=[]
    constraints=set()
    witnesses={}
    sizes_all=Counter()
    examples=0
    for (a,v),orbits in sorted(groups.items()):
        examples+=second(a,v,orbits)
        parts=list(orbits.values())
        ps=union(parts)
        n,k=dim(ps)
        assert n==sum(dim(p)[0] for p,_,_ in parts)
        all_aff=all(affine(p) for p,_,_ in parts)
        for p,_,_ in parts:
            if dim(p)==(3,2):
                print("triangle",a,sparse(v),*sorted("".join(map(str,z[81:])) for z in p))
        sizes_all.update((*dim(p),affine(p)) for p,_,_ in parts)
        counts[len(parts)==1,all_aff,affine(ps)]+=1
        if affine(ps):continue
        keys=set.union(*(es for _,_,es in parts))
        flag=resolved(parts,lambda n,w:n>0)
        exact=resolved(parts,lambda n,w:n)
        suffix=resolved(parts,lambda n,w:w)
        both=resolved(parts,lambda n,w:(n>0,w))
        raw=all(affine(union([p for p in parts if e in p[2]])) for e in keys)
        results[raw,all_aff,flag,exact,suffix,both]+=1
        if not raw:continue
        # Every pair of distinct components already fails affineness,
        # as does the full union. A successful partition separates all pairs.
        for left,right in combinations(parts,2):
            assert not affine(union([left,right]))
            def tags(part):
                return {str(int(n>0))+w for n,w in part[1]}
            for t,u in product(tags(left),tags(right)):
                mask=frozenset(i for i,(x,y) in enumerate(zip(t,u)) if x!=y)
                constraints.add(mask)
                pair=(a,sparse(v),*sorted([t,u]))
                witnesses[mask]=min(pair,witnesses.get(mask,pair))
        flags=split(parts,lambda n,w:int(n>0))
        choices=[i+1 for i in range(11) if resolved(parts,lambda n,w:(n>0,w[i]))]
        if not flag:digits[tuple(choices)]+=1
        assert len(parts)<=3 and len({dim(p) for p,_,_ in parts})==1
        shape[len(parts),n,k,flag]+=1
        assert all_aff and set(flags)=={0,1}
        sizes=[dim(union(flags[b]))[0] for b in (0,1)]
        table.append((a,sparse(v),len(keys),len(parts),n,k,*sizes,
                      int(flag),int(suffix),",".join(map(str,choices)) if choices else "-"))
    assert examples==1 and len(table)==54
    assert all(constraints)
    minimal=sorted(sorted(c) for c in constraints if not any(d<c for d in constraints))
    print("minimal difference sets",minimal)
    for mask in minimal:
        print("witness",*witnesses[frozenset(mask)])
    for k in range(13):
        solutions=[p for p in combinations(range(12),k)
                   if all(not c.isdisjoint(p) for c in constraints)]
        if solutions:
            print("minimum separating sets",solutions)
            break
    print("component size rank affine count")
    for key,val in sorted(sizes_all.items()):print(*key,val)
    print("one_component components_affine union_affine count")
    for key,val in sorted(counts.items()):print(*map(int,key),val)
    print("parts_affine components_affine flag exact suffix flag+suffix count")
    for key,val in sorted(results.items()):print(*map(int,key),val)
    print("components size rank flag count")
    for key,val in sorted(shape.items()):print(*key,val)
    print("digits with flag for residual cases",sorted(digits.items()))
    print("low canonical_E raw_keys components size rank nozeros positive flag suffix digits_with_flag")
    for row in table:print(*row)


if __name__=="__main__":
    from reconstruct import rows
    classify(group(export(sys.argv[1]) if len(sys.argv)>1 else rows()))
