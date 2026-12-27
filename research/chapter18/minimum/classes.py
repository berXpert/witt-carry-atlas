"""Necessary projected histories only. A retained class need not be realized."""
from scan import tools, HERE

g = [tuple(map(int,l.split())) for l in tools["TABLE"].read_text().splitlines()]
clip = lambda x: min(x,244)
units = {j for _,_,_,a,b in g for j in (a,b)}
pairs = {g[j][:2] for j in units}


def possible(d, e):
    return (clip(d),clip(e)) in pairs


# The safety replay resolves otherwise clipped rises from equal pairs.
rises = {tuple(map(int,line.split())) for line in
         (HERE / "safety.txt").read_text().splitlines()[2:]}


def classes(s):
    if s % 2 == 0 and any(g[i][:2] == (clip(24*s),)*2
                          and g[g[i][2]][0] == clip(63*s//2) for i in units):
        if 24*s > 243 or 63*s//2 <= 243 or (8*s, 63*s//2) in rises:
            yield "rise"
    if possible(16*s,24*s):
        yield "unit"
    if possible(12*s,16*s):
        yield "boundary"
    if s % 2 == 0 and possible(12*s,21*s):
        yield "strict"
    # Double zero would require v=(13s,12s), hence a unit edge
    # descending from the tie (4s,8s) by Safe.descent.
    if possible(13*s,12*s):
        yield "double"


if not __debug__:
    raise RuntimeError("enable assertions")
assert len(g)==1954
pending = sorted({p for i in units for p,e,_,a,b in [g[i]]
                  if p%2==0 and 82<=p<=8*161//9 and e==clip(2*p)
                  and any(g[j][:2]==(244,244) for j in (a,b))})
print("unscreened exceptional p", *pending)
assert pending[0] == 96
for s in range(6,18):
    print(s,*classes(s))
