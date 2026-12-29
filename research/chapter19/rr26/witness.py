"""RR26. Reconstruct the minimizing set directly from the 51 coordinates."""
from collections import Counter
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("enable assertions")


def select(p):
    x,s,w = p[0],p[23],p[28]
    u,v,t = p[14],p[37],p[45]
    D = (v-s*x*u)%3
    if not p[2]:  # special 32814
        return
    if w and x!=s:
        if w==x:
            return 'half'
        if p[11]==p[17]==0 and (p[20]==0 or p[20]==u==3-x):
            return 'extra'
    elif w:
        if u==D:
            return 'equal'
    elif x!=s:
        if D==3-t:
            return 'opposite mixed'
    elif D==0 and t==u==3-x:
        return 'equal mixed'


if __name__=='__main__':
    rows = Path(sys.argv[1]).read_text().splitlines()
    assert len(rows)==len(set(rows))==720
    counts = Counter()
    for row in sorted(rows):
        p = tuple(map(int,row))
        assert len(p)==46 and max(p)<3
        part = select(p)
        if part:
            assert p[2] and (p[28] or (p[37]-p[23]*p[0]*p[14])%3!=p[45])
            counts[part] += 1
            print(row)
    assert counts=={'half':162,'extra':8,'equal':8,'opposite mixed':12,'equal mixed':2}
