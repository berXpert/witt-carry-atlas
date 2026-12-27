"""Simultaneous g refinements on the eight linked fibers."""
from pathlib import Path
from runpy import run_path
from itertools import product
from collections import Counter,defaultdict

if not __debug__:
    raise RuntimeError("enable assertions")

root=Path(__file__).resolve().parents[1]
f=run_path(str(root/"fibers12/check.py"))
r=run_path(str(root/"realize/predict.py"))
pairs=list(product((1,2),repeat=2))
cube=r["cube"]
zero=bytes(10)


def scale(c,v):
    return bytes(c*t%3 for t in v)


def sub(v,w):
    assert len(v)==len(w)
    return bytes((x-y)%3 for x,y in zip(v,w))


def jets(src,y):
    """Extra g slots and target Y slots, all in offset coordinates."""
    s,g,e=src
    u=g[0]
    tail=e[81:]
    a=cube(y,30)
    source=scale(u,sub(tail,scale(s,a)))
    yp=sub(scale(-s,tail[:10]),a[:10])
    ep=sub(scale(u,tail),cube(tail,30))
    target=scale(-u,sub(ep,scale(-s,cube(yp,30))))
    return source,yp,target


def reconstruction(keys):
    observed=defaultdict(set)
    seen=set()
    for w,A,B in r["collect"]():
        if (A,B) in seen:continue
        seen.add((A,B))
        for i,j in pairs:
            U,V,_=r["extend"](A,B,27,i,j)
            for k,l in pairs:
                X,W,Y=r["extend"](U,V,81,k,l)
                s=W[0]
                if not s:continue
                g=tuple(s*X[i]%3 for i in (0,162,216,234,240,242))
                E=sub(scale(s,W),r["mul"](X,X,273))
                src=(s,g,E[162:])
                if src not in keys:continue
                assert not any(E[:162])
                T,S,R=r["extend"](X,W,243,3-s,3-s)
                assert S[0]==3-s
                assert jets(src,Y[81:91])==(scale(s,X[243:]),R[243:253],scale(-s,T[729:]))
                observed[src].add(Y[:91])
    assert set(observed)==keys
    return observed


def first(v):
    return next((i for i,x in enumerate(v) if x),10)


def differences(points):
    return {sub(x,y) for x in points for y in points}


def counts(c):
    return ",".join(f"{k}:{n}" for k,n in sorted(c.items()))


def schedule(src,rows,saturated):
    s,g,e=src
    u=g[0]
    js={y[81:]:jets(src,y[81:]) for y in rows}
    assert len(js)==len(rows)
    origin=min(js)
    if saturated:
        ds={sub(y,origin) for y in js}
        assert ds=={bytes(3)+bytes([q,q*g[3]*e[99]%3])+bytes(z)
                    for q in range(3) for z in product(range(3),repeat=5)}
    else:
        ds=differences(js)
    lines=["leading degree : nonzero differences "+counts(Counter(405+first(d) for d in ds if d!=zero))]
    for d in ds:
        formal=scale(-u,d)
        actual=scale(-1,cube(d,10))
        assert (formal==actual)==(d==zero)
        assert first(formal)==first(d) and first(actual)==min(3*first(d),10)
        assert scale(-s*u,cube(formal,30))==scale(-u,scale(-s*u,cube(d,30)))
    result=[]
    for r0 in range(31):
        k=(r0+2)//3
        blocks=defaultdict(set)
        target=defaultdict(set)
        for y,(h,yp,hp) in js.items():
            blocks[h[:r0]].add(y)
            target[hp[:r0]].add(yp)
            assert sub(h,js[origin][0])==scale(-s*u,cube(sub(y,origin),30))
            assert sub(yp,js[origin][1])==scale(-1,cube(sub(y,origin),10))
            assert sub(hp,js[origin][2])==scale(-s*u,cube(sub(yp,js[origin][1]),30))
        assert len(blocks)==len({y[:k] for y in js})
        assert len(target)==len({yp[:k] for _,yp,_ in js.values()})
        live={d for d in ds if first(d)>=k}
        independent=set.union(*(differences(t) for t in target.values()))
        linked=set()
        for block in blocks.values():
            assert len({js[y][2][:r0] for y in block})==1
            if saturated:
                assert len(block)==len(live)
            else:
                assert differences(block)<=live
            p={js[y][1] for y in block}
            assert len(p)==(3 if r0<10 else 1)
            linked.update(differences(p))
        def passes(pool):
            return {d for d in live if scale(-u,d) in pool}
        assert passes(linked)=={d for d in live if first(d)>=(9 if r0<10 else 10)}
        assert passes(independent)=={d for d in live if first(d)>=9}
        row=(10-k,counts(Counter(map(len,blocks.values()))),len(live),len(linked),
             len(passes(linked)),len(passes(independent)))
        if result and result[-1][2]==row:result[-1][1]=r0
        else:result.append([r0,r0,row])
    lines.append("first_r last_r kernel_dimension size:blocks live actual accepted_linked accepted_forgotten")
    lines.extend(f"{i} {j} "+" ".join(map(str,row)) for i,j,row in result)
    return lines


def main():
    keys={f["observations"](*signs) for signs in product((1,2),repeat=3)}
    observed=reconstruction(keys)
    versions={}
    for src in sorted(keys):
        raw=observed[src]
        assert raw==f["original"](src)
        sat=f["orbit"](src,raw)[src]
        assert (len(raw),len(sat))==(8,729)
        for label,points in (("raw",raw),("saturated",sat)):
            rows=schedule(src,points,label=="saturated")
            assert versions.setdefault(label,rows)==rows
    print("keys",len(keys),"refinements per key",31)
    for label,lines in versions.items():
        print(label)
        print(*lines,sep="\n")


if __name__=="__main__":main()
