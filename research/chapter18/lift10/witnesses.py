"""Independent ghost witnesses, including a pair with inequivalent parents."""
from runpy import run_path
from math import comb
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
arc=run_path(str(root/"arcs/check.py"))
pair=arc["ghost_reader"](1244)
sys.path.insert(0,str(root/"orbits"))
from classify import canonical


def measure(w):
    a,b=pair(w)
    x,y=pair(w[:-1])
    s=b[972]
    assert x[324]==s and not any(x[:324]) and not any(a[:486]) and a[486]
    g=[s*(i+j)%3 for i,j in zip(a,b)]
    e=[(s*j-i)%3 for i,j in zip(arc["power"](a,2,3),b)]
    assert not any(e[:1134])
    assert (s*(e[1215]+sum(g[i]*g[1215-i] for i in range(486,730))))%3==x[405]
    return (s,g[:729],int(w[-1]),y[648]),bytes(e[1134:]),x,g[729]

w="11112212121"
(s,g,b,m),e,x,h=measure(w)
assert not any(g[1::2]) and not any(e[1::2]) and x[405] and h
print("negation",w,x[405],h)

for w,v,cut in (("11112112212","11212112212",406),("21122211211","22111111121",405)):
    u,e,x,_=measure(w)
    t,f,y,_=measure(v)
    assert u==t and x[:cut]==y[:cut] and x[cut]!=y[cut]
    if cut==406:
        assert e==f
    else:
        assert canonical(e)==canonical(f)
        assert {i for i,a in enumerate(x[:405]) if a}=={324,396}
        assert x[324]==x[396]==1 and y[405]==0
        # Contribution at 405 from linear coefficient 1 and quadratic coefficient c.
        for c in range(3):
            assert sum(comb(i,405-i)*c**(405-i) for i in (324,396))%3==0
    print("pair",w,v,cut,x[cut],y[cut])
