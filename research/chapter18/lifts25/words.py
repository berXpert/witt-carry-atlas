"""Retain a realizing word for each full joint jet."""
from pathlib import Path
from runpy import run_path

root=Path(__file__).resolve().parents[1]
prev=run_path(str(root/'lifts24/data.py'))
wide,extend,mul,pairs=map(prev.get,('wide','extend','mul','pairs'))


def collect():
    step,read,state=wide["r"]["machine"](215)
    seen=set()
    while state not in seen:
        seen.add(state)
        def walk(u,word):
            kids=step(u)
            if len(word)==7:
                A=read(u)
                B=bytes((a-b)%3 for a,b in zip(read(kids[0]),A))
                assert not any(A[:54]) and not any(B[:108])
                yield bytes(A[54:162]),B[108:],'0'*(len(seen)-1)+word
            else:
                for b in (1,2):yield from walk(kids[b],word+str(b))
        yield from walk(state,'')
        state=step(state)[0]
    assert step(state)[0]==state and len(seen)==104


def generate():
    cache=set()
    out={}
    for A,B,word in collect():
        if (A,B) in cache: continue
        cache.add((A,B))
        for a,b in pairs:
            U,V,_=extend(A,B,27,a,b)
            for c,d in pairs:
                X,W,Y=extend(U,V,81,c,d)
                s=Y[0]
                if not s: continue
                E=bytes((s*u-v)%3 for u,v in zip(W,mul(X,X,324)))
                assert not any(E[:162])
                sig=str(s)+"".join(str(s*X[i]%3) for i in (0,162,216,234,240,242))
                out.setdefault((sig,E[162:],Y[:108]),word+str(a)+str(b)+str(c)+str(d))
    assert len(cache)==4622 and len(out)==28128
    return out
