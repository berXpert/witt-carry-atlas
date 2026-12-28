"""All signed ties at scale 243, arbitrary initial zeros."""
from pathlib import Path
from runpy import run_path
from collections import defaultdict
from itertools import product

wide=run_path(str(Path(__file__).resolve().parents[1]/'lifts23/data.py'))
extend,mul=wide['extend'],wide['mul']
pairs=list(product((1,2),repeat=2))


def generate():
    cache=set()
    out=defaultdict(set)
    for A,B in wide['collect']():
        if (A,B) in cache: continue
        cache.add((A,B))
        for a,b in pairs:
            U,V,_=extend(A,B,27,a,b)
            for c,d in pairs:
                X,W,Y=extend(U,V,81,c,d)
                if not Y[0]:continue
                s=Y[0]
                E=bytes((s*u-v)%3 for u,v in zip(W,mul(X,X,324)))
                assert not any(E[:162])
                assert {i for i,x in enumerate(X[:243]) if x}<={0,162,216,234,240,242}
                sig=str(s)+"".join(str(s*X[i]%3) for i in (0,162,216,234,240,242))
                out[sig,E[162:]].add(Y[:108])
    assert len(cache)==4622
    return out
