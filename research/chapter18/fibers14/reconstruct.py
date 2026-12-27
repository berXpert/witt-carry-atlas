"""Generate joint windows with their histories from degree 164."""
from functools import lru_cache
from itertools import product
from pathlib import Path
from runpy import run_path

r=run_path(str(Path(__file__).resolve().parents[1]/"realize/predict.py"))


@lru_cache(None)
def tails(A,B):
    out=[]
    for a,b in product((1,2),repeat=2):
        U,V,_=r["extend"](A,B,27,a,b)
        for c,d in product((1,2),repeat=2):
            X,W,Y=r["extend"](U,V,81,c,d)
            if not Y[0]:continue
            s=Y[0]
            E=bytes((s*u-v)%3 for u,v in zip(W,r["mul"](X,X,273)))
            assert not any(E[:162])
            assert {i for i,x in enumerate(X[:243]) if x}<={0,162,216,234,240,242}
            low=str(s)+"".join(str(s*X[i]%3) for i in (0,162,216,234,240,242))
            out.append((f"{a}{b}{c}{d}",low,E[162:],Y[:91]))
    return out


def rows():
    for i,(w,A,B) in enumerate(r["collect"]()):
        assert len(w)==7 and int(w.translate(str.maketrans("12","01")),2)==i%128
        for suffix,low,e,y in tails(A,B):
            yield i//128,w+suffix,low,e,y
    assert i+1==78*128
