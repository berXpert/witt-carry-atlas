"""Recover intrinsic digits and components on the 33 residual unions."""
from collections import Counter,defaultdict
from pathlib import Path
from runpy import run_path
import sys

root=Path(__file__).resolve().parents[1]
prev=run_path(str(root/"fibers14/check.py"))
c=prev['c']
sparse=prev["sparse"]


def select():
    tail=(root/"fibers14/expected.txt").read_text().split("digits_with_flag\n")[1]
    keys={tuple(line.split()[:2]) for line in tail.splitlines() if line.split()[8]=="0"}
    assert len(keys)==33
    cache=(root/"fibers13/expected.txt").read_text().split("parts n dim affine\n")[1]
    child={(a,e) for line in cache.splitlines() for a,e,v in [line.split()[:3]] if (a,v) in keys}
    return keys,child


def groups(rows):
    keys,child=select()
    raw=defaultdict(set)
    for n,w,a,e,y in rows:
        raw[a,e,y].add((int(n>0),w))
    assert len(raw)==6918
    out=defaultdict(dict)
    for (a,e,y),hist in sorted(raw.items()):
        if (a,sparse(e)) not in child:continue
        v,ys,h=c["align"](e,{y})
        ps=c["clean"]({p for u in ys for p in c["extend"](u,h)})
        assert all(len(p)>=90 for p in ps)
        points=frozenset(q for p in ps for q in ([p] if len(p)==91 else [p+bytes([i]) for i in range(3)]))
        kind=rule(a,v,points)
        z=min(points)
        assert read(kind,a,v,y,e,z)==read(kind,a,v,z,v,z)
        out[a,v].setdefault(points,set()).update(hist)
    assert keys=={(a,sparse(v)) for a,v in out}
    return out


def rule(a,v,ps):
    if v[1212-1134]:return "D"
    if v[1221-1134]:return "F"
    if len(ps)==3:return "L"
    if a=="1201200":return "T"
    if a[1:]=="112200":return "P"
    assert a[1:]=="200100"
    return "R"


def leading(v,e):
    # Strip successive coefficients of H/lambda using the even powers
    # of the canonical child at 1218+3j. Odd powers start at 1241.
    x=v
    for j in range(1,8):
        i=1218+3*j-1134
        x=c["step"](x,1134,j,(x[i]-e[i])*(-1 if j==2 else 1)%3)
        assert x[i]==e[i]
    return (1+e[1241-1134]-x[1241-1134])%3


def read(kind,a,v,y,e,z):
    s=int(a[0])
    def E(i):return e[i-1134]
    def Y(i):return y[i-324]
    def b(i):return z[i-324]
    B,C,D=(v[i-1134] for i in (1188,1206,1212))
    if kind=="D":
        X=D*E(1218)
        U=D*(E(1224)-C*X)
        V=D*(E(1242)-B*X-C*U)
        q=Y(414)-b(396)*X-b(402)*U-b(404)*V
    elif kind=="F":q=Y(414)+s*C*E(1224)
    elif kind=="L":q=E(1215)*Y(411)+s*E(1244)
    elif kind=="P":q=E(1217)*Y(405)
    elif kind=="R":q=E(1217)*(Y(411)-s*E(1221))
    else:
        assert kind=="T"
        return str(leading(v,e)*(Y(405)+E(1221))%3)+str((Y(414)+E(1224))%3)
    return str(q%3)


def labels(a,v,ps):
    kind=rule(a,v,ps)
    z=min(ps)
    x=read(kind,a,v,z,v,z)
    for y in ps:
        assert x==read(kind,a,v,y,v,z)
        for h in range(1,12):
            for b in (1,2):
                e,u=v,y
                for j in range(h,0,-1):
                    e=c["step"](e,1134,j,(b+j-h)%3)
                    u=c["step"](u,324,j,(b+j-h)%3)
                for sign in range(2):
                    assert x==read(kind,a,v,u,e,z),(a,kind,x,sign,h,b)
                    e,u=c["negative"](e),c["negative"](u)
    return x


def show(groups):
    counts=Counter()
    patterns=Counter()
    source=(root/"fibers14/expected.txt").read_text().split("digits_with_flag\n")[1]
    old={(a,v):mask for line in source.splitlines() for a,v,*_,mask in [line.split()]}
    print("signature E rule Y_before405 variable recovered components")
    for (a,v),parts in sorted(groups.items()):
        kind=rule(a,v,next(iter(parts)))
        counts[kind]+=1
        varying=[i for i in range(11) if len({w[i] for hist in parts.values() for f,w in hist})>1]
        got=[i for i in varying if all(len({w[i] for f,w in hist})==1 for hist in parts.values())]
        assert got and old[a,sparse(v)]==",".join(str(i+1) for i in got)
        for i in got:
            assert len({(f,w[i]) for hist in parts.values() for f,w in hist})==sum(
                len({(f,w[i]) for f,w in hist}) for hist in parts.values())
        assert any({f for f,w in hist}=={0,1} for hist in parts.values()) or kind=="T"
        patterns[tuple(i+1 for i in got)]+=1
        fields={}
        z=min(next(iter(parts)))
        low=",".join(f"{i}={t}" for i,t in enumerate(z[:81],324) if t)
        for ps,hist in parts.items():
            q=labels(a,v,ps)
            assert q not in fields
            assert all(y[:81]==z[:81] for y in ps)
            flags="".join(map(str,sorted({f for f,w in hist})))
            val="".join(next(iter({w[i] for f,w in hist})) for i in got)
            tails=",".join("".join(map(str,y[81:])) for y in sorted(ps))
            fields[q]=f"{q}/{flags}/{val}/{tails}"
        print(a,sparse(v),kind,low,*(",".join(str(i+1) for i in ix) for ix in (varying,got)),*(fields[k] for k in sorted(fields)))
    print("rules",sorted(counts.items()))
    print("intrinsic digits",sorted(patterns.items()))


if __name__=="__main__":
    rows=run_path(str(root/"fibers14/reconstruct.py"))["rows"]
    show(groups(prev["export"](sys.argv[1]) if len(sys.argv)>1 else rows()))
