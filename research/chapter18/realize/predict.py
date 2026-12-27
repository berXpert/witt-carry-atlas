"""Reconstruct all terminal measurements from degree 164 after seven units."""
from collections import defaultdict,Counter
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

machine=run_path(str(Path(__file__).resolve().parents[1]/"decoder/deep.py"))["machine"]


def mul(a,b,n):
    # Each convolution coefficient is <= 4*n < 2^16.
    def pack(x):
        v=bytearray(2*len(x))
        v[::2]=x
        return int.from_bytes(v,"little")
    u=(pack(a)*pack(b)).to_bytes(2*(len(a)+len(b)),"little")
    return bytes((u[2*i]+u[2*i+1])%3 for i in range(n))


def cube(a,n):
    z=bytearray(n)
    z[::3]=a[:(n+2)//3]
    return bytes(z)


def extend(A,B,m,a,b):
    n=3*m+30
    width=m+30
    assert len(A)==len(B)==width
    assert A[0]
    Y=bytes((x-a*y)%3 for x,y in zip(B,mul(A,A,width)))
    X=bytearray(cube(A,n))
    fourth=mul(cube(A,width),A,width)
    for i,(p,q) in enumerate(zip(fourth,mul(Y,Y,width)),2*m):
        X[i]=(X[i]+a*p-b*q)%3
    if m==27:
        for i,c in enumerate(mul(fourth,A,3),4*m):
            X[i]=(X[i]+c)%3
    W=bytearray(cube(Y,n))
    if m==27:
        for i,c in enumerate(mul(W,Y,3),4*m):
            W[i]=(W[i]+b*c)%3
    return bytes(X),bytes(W),Y


def collect():
    step,read,state=machine(164)
    seen=set()
    while state not in seen:
        assert len(seen)<133
        seen.add(state)
        def walk(u,w):
            kids=step(u)
            if len(w)==7:
                A=read(u)
                B=tuple((a-b)%3 for a,b in zip(read(kids[0]),A))
                assert not any(A[:54]) and not any(B[:108])
                yield w,bytes(A[54:111]),bytes(B[108:165])
                return
            for b in (1,2):
                yield from walk(kids[b],w+str(b))
        yield from walk(state,"")
        state=step(state)[0]
    assert step(state)[0]==state
    print("zero states",len(seen),"fixed at",len(seen)-1)


def dimension(fiber):
    first=min(fiber)
    pivots={}
    for t in sorted(fiber):
        v=[(x-y)%3 for x,y in zip(t,first)]
        for j,a in enumerate(v):
            if not a:continue
            if j not in pivots:
                pivots[j]=[a*x%3 for x in v]
                break
            v[:]=[(x-a*y)%3 for x,y in zip(v,pivots[j])]
    assert all(j>=81 for j in pivots)
    return len(pivots)


def main(path):
    cache=set()
    terms=defaultdict(set)
    for w,A,B in collect():
        if (A,B) in cache:continue
        for a,b in product((1,2),repeat=2):
            U,V,_=extend(A,B,27,a,b)
            for c,d in product((1,2),repeat=2):
                X,W,Y=extend(U,V,81,c,d)
                if not Y[0]:continue
                s=Y[0]
                E=bytes((s*u-v)%3 for u,v in zip(W,mul(X,X,273)))
                key=(s,bytes(s*v%3 for v in X[:243]),E)
                for i in (1,2,4,5,7,8):
                    assert E[243+i]==X[0]*(1+d*s)*Y[81+i]%3
                if w=="1111111" and (a,b,c,d)==(1,1,1,2) and not cache:
                    print("example s x E1216 Y406",s,X[0],E[244],Y[82])
                terms[key].add(Y[:91])
        cache.add((A,B))
    print("prefixes",len(cache),"fibers",len(terms),sorted(Counter(map(len,terms.values())).items()),flush=True)
    print("size, span, count")
    counts=Counter((len(f),dimension(f)) for f in terms.values())
    for k,n in sorted(counts.items()): print(*k,n)
    print("first eight-jet fiber, degrees 405 to 414")
    for y in sorted(next(f for f in terms.values() if len(f)==8)):
        print("".join(map(str,y[81:])))
    if path is None:return
    observed=defaultdict(set)
    with open(path) as f:
        for i,line in enumerate(f,1):
            w,s,*r=line.split()
            g=bytearray(243)
            for j,c in zip((0,162,216,234,240,242),r):g[j]=int(c)
            e=bytes(162)+bytes(map(int,r[7]))
            observed[int(s),bytes(g),e].add(bytes(map(int,r[8])))
    print(i,len(observed),terms==observed,flush=True)
    assert terms==observed


if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    main(sys.argv[1] if len(sys.argv)>1 else None)
