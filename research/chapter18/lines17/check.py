"""Joint cutoff and coefficient certificates for two line pairs."""
from collections import defaultdict
from pathlib import Path
from runpy import run_path
import sys

root=Path(__file__).resolve().parents[1]
c=run_path(str(root/"fibers13/check.py"))
prev=run_path(str(root/"fibers14/check.py"))
substitutions=run_path(str(root/"triangles16/check.py"))["substitutions"]
V="1215=1,1239=1,1241=1"
A="1215=1,1233=2"
B="1134=2,1206=1,1218=2"
C="1134=1,1188=1,1206=1,1217=1"


def canonical(rows):
    groups=defaultdict(set)
    raw=defaultdict(set)
    for n,w,a,e,y in rows:
        if a in ("1122100","2122100"):
            raw[int(a[0]),e,y].add(int(w[2]))
    for (s,e,y),digits in sorted(raw.items()):
        v,ys,h=c["align"](e,{y})
        ps=c["clean"]({p for u in ys for p in c["extend"](u,h)})
        if c["sparse"](v)==V:
            assert {(s+p[87])%3 for p in ps}==digits and len(digits)==1
        groups[s,v].update(ps)
    assert len(groups)==18
    return groups


def move(pair,h,b):
    e,y=pair
    return c["step"](e,1134,h,b),c["step"](y,324,h,b)


def diff(left,right):
    return {tag+str(i) for tag,base,x,y in zip("EY",(1134,324),left,right)
            for i,(p,q) in enumerate(zip(x,y),base) if p!=q}


def witnesses(s,points,others):
    # A signed linear term and a single correction of index three.
    def point(q,sign=1,b=0):
        pair=points[q,0]
        if sign==2:pair=tuple(map(c["negative"],pair))
        return move(pair,3,2*b*sign%3)
    for r in (0,1,2):
        assert diff(points[0,r],points[s,r])=={"Y411"}
        assert diff(move(points[0,r],3,1),points[s,r])=={"E1244"}
    # This one observation forces all three probes.
    ref=point(0,1,2)
    probes=[diff(ref,point(s,sign,b)) for sign,b in ((1,2),(1,0),(2,2))]
    assert probes==[{"Y411"},{"E1244"},{"E1215","E1239","E1241"}]
    print("mandatory",*(sorted(x) for x in probes))
    # With membership unknown, a different observation needs four.
    ref=point(0)
    assert diff(ref,point(s))=={"Y411"}
    assert diff(ref,point(s,1,1))=={"E1244"}
    remain=None
    for name in (A,B,C):
        pair=others[name]
        steps=[]
        if name==C:
            for h,axis,index in ((4,1,87),(22,0,105),(24,0,107),(27,0,110)):
                b,= [a for a in range(3) if move(pair,h,a)[axis][index]==ref[axis][index]]
                pair=move(pair,h,b)
                steps.append((h,b))
        mask=diff(ref,pair)
        assert mask and mask.isdisjoint({"Y411","E1244"})
        remain=mask if remain is None else remain & mask
        print("outside",name,steps,"differences",sorted(mask))
    assert not remain


def check(groups,s):
    outside={}
    points={}
    for (a,v),ps in sorted(groups.items()):
        if a!=s:continue
        name=c["sparse"](v)
        # Non-cube terms below degree 1242 consist precisely of
        # the 1217 term on C or 1241 on the target.
        assert [i for i,x in enumerate(v[:108],1134) if x and i%3]==(
            [1217] if name==C else [1241] if name==V else [])
        ps=c["clean"](ps)
        print(s,name,c["dimensions"](ps)[0])
        if name!=V:
            outside[name]=(v,min(ps).ljust(91,b'\0'))
            continue
        for y in ps:
            q,r=y[87],y[90]
            assert len(y)==91 and q in (0,s)
            terms={324:s,378:s,396:s,402:3-s,411:q,414:r}
            assert y==bytes(terms.get(i,0) for i in range(324,415))
            points[q,r]=(v,y)
        assert len(points)==6
        trials=0
        by_parent=defaultdict(set)
        for sign in (1,2):
            signed=(lambda x:x) if sign==1 else c["negative"]
            for e,ys in substitutions(signed(v),[signed(y) for _,y in points.values()],1,4):
                trials+=1
                assert e[81]==e[105]==e[107]==sign
                for (q,r),u in zip(points,ys):
                    assert (e[81]*u[87]+s*e[110])%3==q
                    by_parent[u].add(q)
        assert trials==162 and all(qs=={0,s} for qs in by_parent.values())
        print("substitutions per point",trials,"common parent jets",len(by_parent))
    witnesses(s,points,outside)


if __name__=="__main__":
    rows=run_path(str(root/"fibers14/reconstruct.py"))["rows"]
    groups=canonical(prev["export"](sys.argv[1]) if len(sys.argv)>1 else rows())
    for s in (1,2):
        check(groups,s)
