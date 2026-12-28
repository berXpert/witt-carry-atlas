"""Exact windows up to width 81 from degree 215 after seven units."""
from pathlib import Path
from collections import defaultdict
from runpy import run_path
from itertools import product

root=Path(__file__).resolve().parents[1]
r=run_path(str(root/"realize/predict.py"))
f=run_path(str(root/"fibers12/check.py"))
cube,mul=r["cube"],r["mul"]
pairs=list(product((1,2),repeat=2))


def extend(A,B,m,a,b):
    n=3*m+81
    width=m+81
    assert len(A)==len(B)==width
    Y=bytes((x-a*y)%3 for x,y in zip(B,mul(A,A,width)))
    X=bytearray(cube(A,n))
    fourth=mul(cube(A,width),A,width)
    for i,(p,q) in enumerate(zip(fourth,mul(Y,Y,width)),2*m):
        X[i]=(X[i]+a*p-b*q)%3
    W=bytearray(cube(Y,n))
    if m<81:
        for i,c in enumerate(mul(fourth,A,81-m),4*m):
            X[i]=(X[i]+c)%3
        for i,c in enumerate(mul(W,Y,81-m),4*m):
            W[i]=(W[i]+b*c)%3
    return bytes(X),bytes(W),Y


def collect():
    step,read,state=r["machine"](215)
    seen=set()
    while state not in seen:
        seen.add(state)
        def walk(u,j):
            kids=step(u)
            if j==7:
                A=read(u)
                B=bytes((a-b)%3 for a,b in zip(read(kids[0]),A))
                assert not any(A[:54]) and not any(B[:108])
                yield bytes(A[54:162]),B[108:]
            else:
                for b in (1,2):
                    yield from walk(kids[b],j+1)
        yield from walk(state,0)
        state=step(state)[0]
    assert step(state)[0]==state
    print("zero states",len(seen),"fixed at",len(seen)-1)


def generate():
    target={f["observations"](*k)[:2]:k for k in product((1,2),repeat=3)}
    groups=defaultdict(set)
    cache=set()
    for A,B in collect():
        if (A,B) in cache:continue
        cache.add((A,B))
        for a,b in pairs:
            U,V,_=extend(A,B,27,a,b)
            for c,d in pairs:
                X,W,Y=extend(U,V,81,c,d)
                s=W[0]
                if not s:continue
                g=tuple(s*X[i]%3 for i in (0,162,216,234,240,242))
                if (s,g) not in target:continue
                key=target[s,g]
                E=bytes((s*x-y)%3 for x,y in zip(W,mul(X,X,324)))
                if any(E[:243]):continue
                assert all(not t or i in (0,162,216,234,240,242) for i,t in enumerate(X[:243]))
                # Verify the full-width append and both 81-trit g extensions.
                u=g[0]
                T,S,R=extend(X,W,243,3-s,3-s)
                e=E[243:]
                ep=bytes((u*a-b)%3 for a,b in zip(e,cube(e,81)))
                rp=bytes((-s*a-b)%3 for a,b in zip(e,cube(Y[81:],27)))
                assert rp==R[243:270]
                assert bytes((-s*a-b)%3 for a,b in zip(S,mul(T,T,810)))==bytes(729)+ep
                assert bytes(s*a%3 for a in X[243:])==bytes(u*(a-s*b)%3 for a,b in zip(e,cube(Y[81:],81)))
                assert bytes(-s*a%3 for a in T[729:])==bytes(-u*(a+s*b)%3 for a,b in zip(ep,cube(rp,81)))
                groups[key].add((E[243:],Y[:108]))
    print("windows",len(cache))
    return groups
