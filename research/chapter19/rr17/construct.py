"""RR17. Transport the 72 RR16 bases by three independent ternary parameters."""
from itertools import product
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

here = Path(__file__).resolve().parent
build = run_path(str(here.parent/'rr16/groups/check.py'))['build']
F = range(3)


def move(p,l,r,b):
    x,a,s,w,q,D = p[0],p[1],p[15],p[20],p[8],p[5]-p[22]
    z = 2*(l+1)*(x+s+2*a)
    t = -r*q+2*b*(w+D)
    out = list(p)
    out[11],out[26] = (p[11]+t)%3,(p[26]-t)%3
    out[14],out[29] = (p[14]-z)%3,(p[29]-z)%3
    return tuple(out)


def bases():
    for i,k,signs in product(F,F,product((1,2),repeat=3)):
        seed = build(i,k,signs)
        for params in product(F,repeat=3):
            yield tuple({move(p,*params):v for p,v in row.items()} for row in seed)


if __name__=='__main__':
    for rows in bases():
        for row in rows:
            print(' '.join(''.join(map(str,p))+':'+str(v) for p,v in sorted(row.items())))
