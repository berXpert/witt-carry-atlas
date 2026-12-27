from pathlib import Path
from collections import defaultdict
from itertools import product
from runpy import run_path

root=Path(__file__).resolve().parents[1]
f=run_path(str(root/"fibers12/check.py"))
r=run_path(str(root/"realize/predict.py"))
extend,mul=r["extend"],r["mul"]
pairs=list(product((1,2),repeat=2))


def targets():
    out={}
    for s,u,p in product((1,2),repeat=3):
        src=f["observations"](s,u,p)
        g=bytearray(729)
        g[0],g[486],g[648],g[702]=[(-t)%3 for t in src[1][:4]]
        out[3-s,bytes(g)]=src
    return out


def census():
    dest=targets()
    hits=defaultdict(set)
    cache=set()
    for w,A,B in r["collect"]():
        if (A,B) in cache:continue
        cache.add((A,B))
        for i,j in pairs:
            U,V,_=extend(A,B,27,i,j)
            for k,l in pairs:
                X,W,Y=extend(U,V,81,k,l)
                for a,b in pairs:
                    z=(W[0]-a)%3
                    if not z:continue
                    T,S,R=extend(X,W,243,a,b)
                    g=bytes(z*t%3 for t in T[:729])
                    if (z,g) not in dest:continue
                    src=dest[z,g]
                    E=bytes((z*t-q)%3 for t,q in zip(S,mul(T,T,759)))
                    if any(E[:729]):continue
                    if not E[747] or any(t and n not in (747,756) for n,t in enumerate(E)):continue
                    s,t,_=src
                    D=bytes((W[0]*x-y)%3 for x,y in zip(W,mul(X,X,273)))
                    key=(W[0],tuple(W[0]*X[i]%3 for i in (0,162,216,234,240,242)),D[162:])
                    assert R[:243]==early(src)
                    hits[s,t[0],t[3]].add((a,b,E[729:],R[:253],key==src,Y[81:91]))
    return hits


def norm(e,r,tail):
    if e[18]!=tail[18]:
        e=f["step"](e,3645,0)
        r=f["step"](r,972,0)
    for _ in range(3):
        if e==tail:return r
        e=f["step"](e,3645,1)
        r=f["step"](r,972,1)
    assert False


def early(src):
    y=f["prefix"](*src)
    return bytes((-t)%3 for t in r["cube"](y,243))


def derivatives(seeds):
    queue=list(seeds)
    seen=set(seeds)
    for z in queue:
        for h in range(2,8):
            t=f["step"](z,972,h)
            if t not in seen:
                seen.add(t)
                queue.append(t)
    return {t[243:] for t in seen}


def sub(x,y):
    return bytes((a-b)%3 for a,b in zip(x,y))


def difference(points,u=2):
    return {bytes((-u*t)%3 for t in sub(x,y)) for x in points for y in points}


def intersects(deltas,points):
    return {d for d in deltas if any(sub(x,d) in points for x in points)}


def vector(z):
    return "".join(map(str,z))


def report(hits):
    assert len(hits)==8
    print("s u p | linked raw+saturated | same_pair raw sat | all raw sat | accepted raw sat")
    for (s,u,p),rows in sorted(hits.items()):
        src=f["observations"](s,u,p)
        rawsrc={y[81:] for y in f["original"](src)}
        assert len(rawsrc)==8
        x=(-s*u*p)%3
        tail=bytes({18:u*x%3,27:u*(1-x)%3}.get(i,0) for i in range(30))
        linked=set()
        original=set()
        for a,b,e,y,eq,t in rows:
            if eq and a==b==3-s:
                assert e==tail
                assert y[243:]==bytes({0:t[0],6:-p%3,9:-t[3]%3}.get(i,0) for i in range(10))
                original.add(t)
                linked.add(y[243:])
        assert original==rawsrc and len(linked)==3
        # Reconstruct exactly over the selected target, optionally
        # keeping the appended digits fixed on all predecessor keys.
        def fiber(pair):
            raw=set()
            seeds=set()
            for a,b,e,r0,eq,t in rows:
                if pair and (a,b)!=(3-s,3-s):continue
                if e==tail:raw.add(r0[243:])
                seeds.add(norm(e,r0,tail))
            return raw,derivatives(seeds)
        paired,aligned=fiber(True)
        raw,sat=fiber(False)
        assert linked==paired
        assert len(aligned)==(6 if (u,p)==(1,2) else 3)
        assert all(y[2] or not y[3] for y in sat)
        assert len({y[3] for y in sat if y[2]})<=1
        dr=difference(rawsrc,u)
        ds={bytes(3)+bytes((q,p*x*q%3))+bytes(z) for q in range(3) for z in product(range(3),repeat=5)}
        assert len(dr)==39 and len(ds)==729 and dr<=ds
        assert dr&difference(linked)==ds&difference(linked)=={bytes(9)+bytes([i]) for i in range(3)}
        common=dr&difference(raw)
        broad=intersects(ds,sat)
        assert all(not y[3] for y in broad)
        print(s,u,p,"|",len(linked),"|",len(paired),len(aligned),"|",len(raw),len(sat),"|",len(common),len(broad))
        print("raw target",*sorted(map(vector,raw)))
        print("raw accepted",*sorted(map(vector,common)))
        for name,pts in (("pair",aligned),("all",sat)):
            shapes={vector(y[:4])+"******" if y[2] else vector(y[:9])+"*" for y in pts}
            assert len(pts)==sum(3**v.count("*") for v in shapes)
            print(name,*sorted(shapes))


if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    report(census())
