"""Replay sharp joint cutoffs on both triangle signatures."""
from collections import defaultdict
from pathlib import Path
from runpy import run_path
import sys

root=Path(__file__).resolve().parents[1]
c=run_path(str(root/"fibers13/check.py"))
prev=run_path(str(root/"fibers14/check.py"))
leading=run_path(str(root/"fibers15/check.py"))["leading"]
P,T="1112200","1201200"


def canonical(rows):
    raw=defaultdict(set)
    for n,w,a,e,y in rows:
        if a in (P,T):
            raw[a,e].add(y)
    out=defaultdict(set)
    for (a,e),ys in sorted(raw.items()):
        v,parents,h=c["align"](e,ys)
        out[a,v].update(p for y in parents for p in c["extend"](y,h))
    assert len(out)==12
    triangles={}
    for (a,v),ps in sorted(out.items()):
        ps=c["clean"](ps)
        if a==P:
            assert not any(x and i%3 for i,x in enumerate(v[:83],1134))
            target=bool(v[83])
            for y in ps:
                assert len(y)>=84 and y[0]==1 and not any(y[1:54])
                if not y[54]:
                    assert not any(y[55:72]) and y[72]==1 and not any(y[73:81])
                    assert not y[82]
                assert target==(not y[54] and bool(y[83]))
        else:
            target=bool(v[107])
        print(a,c["sparse"](v),c["dimensions"](ps)[0],int(target))
        if target:
            assert a not in triangles and len(ps)==3 and all(len(y)==91 for y in ps)
            triangles[a]=(v,ps)
    return triangles


def substitutions(e,ys,h,max_h):
    if h>max_h:
        yield e,ys
        return
    for b in range(3):
        yield from substitutions(c["step"](e,1134,h,b),
                                 [c["step"](y,324,h,b) for y in ys],h+1,max_h)


def check(a,v,ps):
    ys=sorted(ps)
    cap=1 if a==P else 7
    size=0
    for sign in (1,2):
        child=v if sign==1 else c["negative"](v)
        parents=ys if sign==1 else [c["negative"](y) for y in ys]
        for e,us in substitutions(child,parents,1,cap):
            size+=1
            if a==P:
                assert e[83]==sign
            else:
                lam=leading(v,e[:108])
                assert lam==sign
                other=bytearray(e[:108])
                other[107]=(other[107]-sign)%3
                assert leading(v,bytes(other))==0
            for y,u in zip(ys,us):
                if a==P:
                    assert (-u[81]*u[83])%3==e[83]*u[81]%3==y[81]
                else:
                    assert lam*(u[81]+e[87])%3==y[81]
                    assert (u[90]+e[90])%3==y[90]
    print(a,"signed substitutions per component",size)
    if a==P:
        return {str(y[81]):(v,y) for y in ys}
    return {str(y[81])+str(y[90]):(v,y) for y in ys}


def collision(table,i,j,b,expected):
    e,y=table[i]
    v,z=table[j]
    if b=="-t":
        v,z=c["negative"](v),c["negative"](z)
    elif b=="t+t^3":
        v,z=c["step"](v,1134,2,1),c["step"](z,324,2,1)
    else:
        assert b=="t"
    def first(x,y,base):
        return next((i for i,(p,q) in enumerate(zip(x,y),base) if p!=q),"-")
    diff=(first(e,v,1134),first(y,z,324))
    assert diff==expected,(i,j,b,diff)
    print(i,j,b,*diff)


if __name__=="__main__":
    rows=run_path(str(root/"fibers14/reconstruct.py"))["rows"]
    triangles=canonical(prev["export"](sys.argv[1]) if len(sys.argv)>1 else rows())
    p=check(P,*triangles[P])
    t=check(T,*triangles[T])
    print("left right right_substitution first_E_difference first_Y_difference")
    collision(p,"1","2","t",("-",405))
    collision(p,"1","2","-t",(1217,407))
    collision(p,"0","1","t",("-",405))
    collision(t,"10","20","t",("-",405))
    collision(t,"10","20","-t",(1241,"-"))
    collision(t,"10","11","t",("-",414))
    collision(t,"10","11","t+t^3",(1224,"-"))
