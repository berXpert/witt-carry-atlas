"""Replay the free coordinates, core projections and recognition witnesses."""
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

root=Path(__file__).resolve().parents[1]
z=run_path(str(root/"lines17/check.py"))
c=z["c"]
sub=z["substitutions"]
move=z["move"]
G="1134=1,1188=2,1206=2,1212=1"
B="1134=2,1206=1,1215=1"
W=B+",1221=1"


def core():
    pts=[((l,b,l*(d-b)%3),d) for l,b,d in product((1,2),range(3),range(2))]
    diffs={tuple((a-b)%3 for a,b in zip(u,v)) for u,i in pts for v,j in pts if i!=j}
    assert len(diffs)==26
    forms=[x for x in product(range(3),repeat=3) if next((i for i in x if i),0)==1]
    def dot(f,x):return sum(a*b for a,b in zip(f,x))%3
    possible=[]
    for f in forms:
        for j in range(3):
            ps=[(x,d) for x,d in pts if dot(f,x)==j]
            good=[g for g in forms if {dot(g,x) for x,d in ps if d==0}.isdisjoint(
                dot(g,x) for x,d in ps if d==1)]
            if not good:break
            if ps:
                assert {d for x,d in ps}=={0,1}
                assert all((f[1] or g[1]) and (f[2] or g[2]) for g in good)
        else:possible.append(f)
    assert all(not f[1]*f[2] for f in possible)
    print("core cross differences",len(diffs),"possible adaptive first forms",possible)


def triangle():
    v=bytes({1134:1,1206:2,1217:1}.get(i,0) for i in range(1134,1245))
    ys=[bytes({324:1,396:1,405:q,407:2,411:(q*q-1)%3}.get(i,0)
              for i in range(324,415)) for q in range(3)]
    for l in (1,2):
        seen=set()
        for e,us in sub(v,ys,1,7):
            if l==2:e,us=c["negative"](e),list(map(c["negative"],us))
            assert e[83]==l
            seen.add(e[84:91])
            for q,y in enumerate(us):
                assert y[81]==l*q%3 and y[82]==0
                for i in range(8):
                    t={4:l,7:e[84]}.get(i,0)
                    assert (y[83+i]+e[83+i])%3==(q*q-1)*t%3
        assert len(seen)==3**7
    print("P signed corrections through index seven",2*len(seen))


def differences(pair,h):
    e,y=pair
    out=[]
    for t in (1,2):
        v,p=move(pair,h,t)
        out.append({i:(b-a)%3 for left,right,start in ((e,v,1134),(y,p,324))
                    for i,(a,b) in enumerate(zip(left,right),start) if a!=b})
    return out


def verify(groups,s):
    rows={}
    for (a,v),ps in groups.items():
        if a!=s:continue
        name=c["sparse"](v)
        assert [i for i,t in enumerate(v[:108],1134) if t and i%3]==(
            [1217] if name==z["C"] else [1241] if name==z["V"] else [])
        rows[name]=(v,sorted(c["clean"](ps)))
    assert len(rows)==9
    v,ys=rows[z["V"]]
    assert len(ys)==6 and {(p[87],p[90]) for p in ys}==set(product((0,s),range(3)))
    states=set()
    for l in (1,2):
        for e,ps in sub(v,ys,1,4):
            if l==2:e,ps=c["negative"](e),list(map(c["negative"],ps))
            assert e[81]==e[105]==e[107]==l
            for p,y in zip(ys,ps):
                d,b,x=s*p[87]%3,e[110],s*y[87]%3
                assert x==l*(d-b)%3 and s*y[84]%3==-l*e[109]%3
                assert all(e[i]==v[i] for i in range(108) if i not in (81,105,107))
                assert all(y[i]==ys[0][i] for i in range(91) if i not in (84,87,90))
                states.add((l,d,b,e[108],e[109],y[90]))
    assert len(states)==4*3**4
    print("s",s,"line states",len(states))
    for name in (z["A"],z["C"],G,B,W):
        e,ps=rows[name]
        print(name,"low",[(i,t) for i,t in enumerate(ps[0][:81],324) if t],
              "tails",*("".join(map(str,p[81:])) for p in ps))
        assert len({p[:81] for p in ps})==1
        for p in ps:
            pair=e,p.ljust(91,b'\0')
            if name==z["A"]:
                assert len(p)==86 and p[81]==p[83]==s
            if name==z["C"]:
                for h in range(8,28):
                    for delta in differences(pair,h):assert min(delta)==1217+h
                for delta in differences(pair,4):
                    assert 1221 in delta and all(i==411 or i>=1221 for i in delta)
            if name in (B,W):
                for delta in differences(pair,3 if name==B else 4):
                    assert 1233 in delta and set(delta)<={1233,1242}
            if name==G:
                for delta in differences(pair,3):
                    assert 407 in delta and all(i==407 or 410<=i<=414 or i>=1221 for i in delta)
                for b in range(3):
                    for delta in differences(move(pair,3,b),7):
                        assert {411,1233}<=set(delta)<={411,414,1233,1242}


if __name__=="__main__":
    core()
    triangle()
    rows=run_path(str(root/"fibers14/reconstruct.py"))["rows"]
    groups=z["canonical"](z["prev"]["export"](sys.argv[1]) if len(sys.argv)>1 else rows())
    for s in (1,2):verify(groups,s)
