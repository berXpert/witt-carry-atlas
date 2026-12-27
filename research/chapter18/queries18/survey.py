from pathlib import Path
from runpy import run_path
from collections import defaultdict
from itertools import product
import sys
root=Path(__file__).resolve().parents[1]
prev=run_path(str(root/"fibers14/check.py"))
c=prev["c"]
sparse=c["sparse"]


def rawdata(rows):
    todo={}
    for line in (root/"fibers15/expected.txt").read_text().splitlines()[1:-2]:
        a,v,k,*_=line.split()
        if k in ("D","F","R","P"):
            todo[a]=(v,k)
    raw=defaultdict(set)
    for n,w,a,e,y in rows:
        if a in todo or a=="1201200":raw[a,e].add(y)
    groups=defaultdict(lambda:defaultdict(set))
    for (a,e),ys in sorted(raw.items()):
        v,us,h=c["align"](e,ys)
        groups[a][v].update(p for u in us for p in c["extend"](u,h))
    assert len(todo)==30 and len(groups["1201200"])==2
    for v,ps in groups["1201200"].items():
        target=v[107]
        assert v==bytes({1134:1,1188:1,1206:1,1218:2,1234:2,1238:2,1240:2,1241:target}.get(i,0) for i in range(1134,1245))
        pairs=[(1,0),(1,1),(2,0)] if target else [(1,1),(2,1)]
        assert c["clean"](ps)=={bytes({324:1,378:1,396:2,405:p,408:1,414:r}.get(i,0) for i in range(324,415)) for p,r in pairs}
    return todo,groups


def support(v,y,k):
    B,C,D=(v[i-1134] for i in (1188,1206,1212))
    if k=="D":
        # q=Y414-b396 X-b402 U-b404 V
        out={414}
        m,n,r=(y[i-324] for i in (396,402,404))
        if r:out.add(1242)
        n-=r*D*C
        if n%3:out.add(1224)
        m-=r*D*B+n*D*C
        if m%3:out.add(1218)
        return out
    if k=="F":return {414,1224}
    if k=="P":return {405,1217}
    if k=="R":return {411,1217,1221}


def sample(v,y,j=4):
    for h in range(1,11):
        for b in (1,2):
            yield c["step"](v,1134,h,b),c["step"](y,324,h,b)
    for b in product(range(3),repeat=j):
        e,u=v,y
        for h,t in enumerate(b,1):
            e,u=c["step"](e,1134,h,t),c["step"](u,324,h,t)
        yield e,u


def protect(right,v,y):
    return frozenset(i for b,r,t in ((1134,v,right[0]),(324,y,right[1])) for i,(x,z) in enumerate(zip(r,t),b) if x!=z)


def reduce_masks(masks):
    out=[]
    for t in sorted(masks,key=lambda m:(len(m),sorted(m))):
        if not any(p<=t for p in out):out.append(t)
    return out


def covers(ms,k):
    if not ms:return []
    if k==0:return None
    for j in sorted(ms[0]):
        sol=covers([q for q in ms if j not in q],k-1)
        if sol is not None:return [j]+sol
    return None


def invariants(v,parents):
    out=defaultdict(set)
    for i in list(range(324,405))+list(range(1134,1215)):
        out[i].update({v[i-1134]} if i>1000 else {p[i-324] for p in parents})
    # All exponents here are even. No shifts into either window.
    assert all(not t or (i%2==0 and i+c['power'](i)>1214) for i,t in enumerate(v[:81],1134))
    assert all(not t or (i%2==0 and i+c['power'](i)>404) for p in parents for i,t in enumerate(p[:81],324))
    for i in (1215,1216,1217):
        for b in range(3):
            for u in (v,c["negative"](v)):
                out[i].add(c["step"](u,1134,1,b)[i-1134])
    return out


def candidates(v,y,k,signature):
    S=support(v,y,k)
    if k=="D" and S=={414,1218,1224,1242}:
        assert v[54]==2 and v[78]==1 and v[72]==0
        assert not y[72] and y[78] and y[80]
        S={414,408,1242}
    if k=='R':S.remove(1217)
    if k=='P' and signature[0]=="2":S.remove(1217)
    return S


def direct(groups,v,supp):
    # For these four signatures the component probes also reject outsiders.
    sub=run_path(str(root/"triangles16/check.py"))["substitutions"]
    seen={}
    for e,ps in groups.items():
        parents=sorted(c["clean"](ps))
        assert all(len(p)==91 for p in parents)
        for base in (e,c["negative"](e)):
            signed=parents if base is e else [c["negative"](p) for p in parents]
            for x,ys in sub(base,signed,1,8):
                for i,y in enumerate(ys):
                    label=i if v==e else -1
                    key=tuple(y[j-324] if j<1000 else x[j-1134] for j in sorted(supp))
                    assert seen.setdefault(key,label)==label
    assert -1 in seen.values()


def test(todo,groups):
    print("signature rule promised recognition promised_probes recognition_probes lower_rows")
    for a,(name,k) in sorted(todo.items()):
        v=next(e for e in groups[a] if sparse(e)==name)
        parents=sorted(c["clean"](groups[a][v]))
        assert all(len(y)==91 for y in parents)
        if k=="R":assert len(parents)==2 and parents[0][87]==0 and parents[1][87]
        if k=="P" and a[0]=="2":assert len(parents)==2 and parents[0][81]==0 and parents[1][81]
        supp=candidates(v,parents[0],k,a)
        inv=invariants(v,parents)
        candidates_inv=list(range(324,405))+list(range(1134,1218))
        if k=="F":
            candidates_inv.append(1218)
        filters=[]
        for e,ps in groups[a].items():
            if e==v:continue
            alt=invariants(e,ps)
            if k=="F":
                assert not any((i%3 and x) or (i==1212 and x) for i,x in enumerate(e[:84],1134))
                inv[1218]={v[84]}
                alt[1218]={e[84]}
            filters.append({i for i in candidates_inv if not inv[i]&alt[i]})
        for size in range(3):
            plus=covers(reduce_masks([frozenset(f) for f in filters if not f&supp]),size)
            if plus is not None:break
        rec=supp|set(plus)
        if a[1:]=="222210":
            direct(groups[a],v,supp)
            rec=supp
        out=[]
        for reco,bound in ((False,len(supp)),(True,len(rec))):
            if reco and a[1:]=="212110":
                from special import lower
                lower(c,v,groups[a])
                assert bound==4
                out.append("tree")
                continue
            for index,y in enumerate(parents):
                masks=set()
                for e,ps in groups[a].items():
                    if not reco and e!=v:continue
                    for p in sorted(c["clean"](ps))[:3]:
                        if e==v and p==y:continue
                        for f in (lambda x:x,c["negative"]):
                            for right in sample(f(e),f(p.ljust(91,b'\0')),2 if e!=v else 4):
                                masks.add(protect(right,v,y))
                ms=reduce_masks(masks)
                if covers(ms,bound-1) is None:
                    out.append(index)
                    break
            else:raise AssertionError((a,reco,bound))
        def tags(p):
            return ",".join(("Y" if i<1000 else "E")+str(i) for i in sorted(p))
        print(a,k,len(supp),len(rec),tags(supp),tags(rec),*out,flush=True)


if __name__=="__main__":
    rows=run_path(str(root/"fibers14/reconstruct.py"))["rows"]
    test(*rawdata(prev["export"](sys.argv[1]) if len(sys.argv)>1 else rows()))
