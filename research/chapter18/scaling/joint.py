"""Recover signed contact and last digit with one rule shared by two scales."""
from transport import audit, states, here, spectrum, costs, defaultdict
import sys
sys.path.insert(0,str(here.parent/"decoder"))
from deep import deep


def collect():
    graph,parents,_=audit["load"]()
    for (s,g,e),w in states(graph,parents,audit["native_machine"](),1,137):
        yield 1,s,g,e,int(w[-1])
    for w,s,g,e,b in deep(249):
        yield 3,s,g,e,b


if not __debug__:
    raise RuntimeError("Enable assertions")
labels=defaultdict(set)
for k,s,g,e,b in collect():
    # All indices refer to g starting at 54k, E starting at 108k.
    assert len(e)==29*k+1
    val=next((3*(108*k+i)//k for i,x in enumerate(e) if x),412)
    key=s,g[0],g[18*k],g[24*k],g[26*k],e[18*k],e[24*k],e[26*k],val
    j,c=spectrum(k,g[:27*k],e[:27*k])
    labels[key].add((b,j//k,c,k))
print("keys",len(labels))
assert all(len({r[:3] for r in values})==1 for values in labels.values())
costs([(key,next(iter(v))[:3]) for key,v in labels.items()],goals=("digit","joint"))
print("s g54 g72 g78 g80 E126 E132 E134 valuation last J/k c scales")
for key,v in sorted(labels.items()):
    print(*key,*next(iter(v))[:3],*sorted(r[3] for r in v))
