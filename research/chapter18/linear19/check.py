"""Exhaust the normal form and the remaining linear choices over F3."""
from collections import Counter,defaultdict
from itertools import product
from pathlib import Path
from runpy import run_path

root=Path(__file__).resolve().parents[1]
sub=run_path(str(root/"triangles16/check.py"))["substitutions"]
c=run_path(str(root/"fibers13/check.py"))


def signed_rows():
    for tau in (0,1):
        v=bytes({1134:1,1188:1,1206:1,1218:2,1234:2,1238:2,1240:2,1241:tau}.get(i,0)
                for i in range(1134,1245))
        pairs=[(1,0),(1,1),(2,0)] if tau else [(1,1),(2,1)]
        ys=[bytes({324:1,378:1,396:2,405:p,408:1,414:r}.get(i,0)
                  for i in range(324,415)) for p,r in pairs]
        for e,parents in sub(v,ys,1,7):
            for sign,f in ((1,bytes),(2,c["negative"])):
                for (p,r),y in zip(pairs,parents):
                    yield tau,p,r,sign,f(e),f(y)


def directions(k):
    for z in product(range(3),repeat=k):
        if next((t for t in z if t),0)==1:yield z


def main():
    base=defaultdict(set)
    cells=defaultdict(set)
    count=0
    for tau,p,r,sign,e,y in signed_rows():
        count+=1
        E=lambda i:e[i-1134]
        Y=lambda i:y[i-324]
        u=tuple(E(1218+3*j) for j in range(1,8))
        x,a,b,d,h,j,k=u
        L=(E(1241)-k+h-x)%3
        M=(Y(405)+x)%3
        assert (L,M)==(tau*sign,p*sign%3)
        assert (Y(414)+a)%3==r
        values={1134:1,1188:1,1206:1,1218:2,1234:2,1235:x,1237:b,
                1238:d-1,1240:j-a-1,1241:L+k-h+x}
        values.update({1218+3*i:t for i,t in enumerate(u,1)})
        assert e[:108]==bytes(values.get(i,0)%3 for i in range(1134,1242))
        parent={324:1,378:1,396:2,405:M-x,408:1,411:-x,414:r-a}
        assert y==bytes(parent.get(i,0)%3 for i in range(324,415))
        for i in (8,9,10):
            assert len({c["step"](e,1134,i,t)[1234+i-1134] for t in range(3)})==3
        label=10*p+r if tau else 0
        base[r,L,M,label].add(u)
        probes=(Y(414),a,h,k,E(1241))
        cells[probes].add((x,Y(405),label))
        assert ((M-L)%3==0)==(label in (10,11))
    assert count==21870 and len(base)==8
    assert all(len(us)==3**7 for us in base.values())
    assert len(cells)==162
    print("r L M label free_prefixes")
    for key,us in sorted(base.items()):print(*key,len(us))
    outcomes=Counter()
    for probes,answers in cells.items():
        r=(probes[0]+probes[1])%3
        safe=[]
        for a,b in directions(2):
            table={}
            for x,y,label in answers:
                key=(a*x+b*y)%3
                if table.setdefault(key,label)!=label:break
            else:safe.append((a,b))
        outcomes[r,tuple(sorted({l for x,y,l in answers})),tuple(safe)]+=1
    print("r labels separating_directions_in_x_y cells")
    for key,n in sorted(outcomes.items()):print(*key,n)
    assert outcomes=={(0,(10,20),((0,1),(1,2))):81,(1,(0,11),((1,0),(1,2))):81}
    for promise in (False,True):
        pts=[(u[:3],u[3]) for u in base if not promise or u[3]]
        diffs={tuple((a-b)%3 for a,b in zip(u,v)) for u,i in pts for v,j in pts if i!=j}
        allowed=[z for z in directions(3) if z not in diffs]
        print("promise",promise,"valid kernel directions",allowed)
        if not promise:assert allowed==[(0,1,1)]


if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    main()
