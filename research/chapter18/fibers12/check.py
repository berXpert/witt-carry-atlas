"""Depth-486 joint substitution and raw fiber tests, trits over F_3."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import comb
from pathlib import Path
from runpy import run_path
import sys

if not __debug__:
    raise RuntimeError("enable assertions")
root=Path(__file__).resolve().parents[1]
# (x,p) -> columns (Y408,..,Y413), omitted Y414 at s=1, omitted at s=2
vertices={
 (1,1):"02122111 10002121 21201212 21221220",
 (1,2):"01110222 10110120 10122001 22120121",
 (2,1):"00201110 00210110 12210200 21200101",
 (2,2):"02102002 02112202 10001020 21211111",
}


def observations(s,u,p,lam=1,c=0):
    # The six g positions start at 486. E is measured from degree 1134.
    v=(1+2*u*(1+p))%3
    w=(1+u+(1-u)*(1-p))%3
    g=(u,v,w,p,0,0)
    x=-s*u*p%3
    h=2*(1+u)%3
    e=bytearray(111)
    e[81],e[99],e[108]=lam*s*h%3,lam*x%3,(1-x-x*c)%3
    return s,g,bytes(e)


def prefix(s,g,e):
    u,v,w,p,_,_=g
    y=bytearray(84)
    x=-s*u*p%3
    lam=e[99]*x%3
    assert lam
    y[0],y[54],y[72],y[78]=s,-s*u*v%3,-s*u*w%3,x
    y[81],y[83]=lam*2*(1+u)%3,lam*p%3
    return bytes(y)


def intrinsic(key,y):
    s,g,e=key
    x,p=y[78],g[3]
    c=(1-x-e[108])*x%3
    return y[:84]==prefix(*key) and (p*y[84]-e[99]*y[85]-x*(1+p)+1+c)%3==0


def original(key):
    s,g,e=key
    low=prefix(*key)
    x,p=low[78],g[3]
    columns=[tuple(map(int,z)) for z in vertices[x,p].split()]
    seen=set()
    predicted=set()
    for weights in product(range(3),repeat=4):
        if sum(weights)%3!=1:continue
        row=bytes(sum(a*b for a,b in zip(weights,col))%3 for col in zip(*columns))
        seen.add((row[0],row[3],row[4]))
        if any(weights[i]*weights[j] for i in range(4) for j in range(i)):continue
        for k in range(3):
            if (k-row[5+s])**2%3==1:
                predicted.add(low+row[:6]+bytes([k]))
    assert len(seen)==27 and len(predicted)==8
    return predicted


def export(path):
    # Optional independent replay from the earlier parent export.
    with open(path) as f:
        for i,line in enumerate(f,1):
            w,s,*r=line.split()
            yield (int(s),tuple(map(int,r[:6])),bytes(map(int,r[7]))),bytes(map(int,r[8]))
    assert i==178752


def census():
    # Calibration check only. Neither test above calls this routine.
    old=run_path(str(root/"realize/predict.py"))
    seen=set()
    for _,A,B in old["collect"]():
        if (A,B) in seen:continue
        seen.add((A,B))
        for a,b in product((1,2),repeat=2):
            U,V,_=old["extend"](A,B,27,a,b)
            for c,d in product((1,2),repeat=2):
                X,W,Y=old["extend"](U,V,81,c,d)
                if not Y[0]:continue
                s=Y[0]
                e=bytes((s*u-v)%3 for u,v in zip(W,old["mul"](X,X,273)))
                assert not any(e[:162])
                assert {i for i,v in enumerate(X[:243]) if v}<={0,162,216,234,240,242}
                g=tuple(s*X[i]%3 for i in (0,162,216,234,240,242))
                yield (s,g,e[162:]),Y[:91]


@lru_cache(None)
def moves(start,n,h):
    return [(i,i+h*j,comb(start+i,j)%3)
            for i in range(n) for j in range(1,(n-i-1)//h+1)
            if comb(start+i,j)%3]


@lru_cache(384)
def step(z,start,h):
    if not h:
        return bytes(v*(-1)**(i+start)%3 for i,v in enumerate(z))
    a=bytearray(z)
    for i,j,f in moves(start,len(z),h):
        a[j]=(a[j]+f*z[i])%3
    return bytes(a)


def orbit(key,fiber):
    s,g,e=key
    queue=[(e,y) for y in fiber]
    seen=set(queue)
    out=defaultdict(set)
    for r,y in queue:
        k=s,g,r
        assert intrinsic(k,y)
        out[k].add(y)
        for h in range(8):
            pair=step(r,1134,h),step(y,324,h)
            if pair not in seen:
                seen.add(pair)
                queue.append(pair)
    return out


def main():
    raw=defaultdict(set)
    for k,y in (export(sys.argv[1]) if len(sys.argv)>1 else census()):
        raw[k].add(y)
    assert len(raw)==6374
    largest={k for k,t in raw.items() if len(t)==8}
    keys={observations(*signs) for signs in product((1,2),repeat=3)}
    assert largest==keys and len(keys)==8
    print("raw fibers",len(raw),"largest",len(keys))
    print("s u p x raw size / parents over fixed key / child images / joint images")
    allkeys=set()
    for key in sorted(keys):
        s,g,e=key
        u,p=g[0],g[3]
        predicted=original(key)
        assert raw[key]==predicted
        images=orbit(key,predicted)
        assert set(images)=={observations(s,u,p,l,c) for l in (1,2) for c in range(3)}
        assert not allkeys.intersection(images)
        allkeys.update(images)
        assert set(images).intersection(raw)=={key}
        assert all(len(t)==729 for t in images.values())
        y=min(y for y in predicted if step(y,324,7) not in predicted)
        moved=step(y,324,7)
        assert step(e,1134,7)==e and moved not in predicted
        print(s,u,p,e[99],len(predicted),len(images[key]),len(images),sum(map(len,images.values())))
    print("child jets",len(allkeys),"joint jets",729*len(allkeys))


if __name__=="__main__":
    main()
