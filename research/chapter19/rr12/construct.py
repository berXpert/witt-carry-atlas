"""RR12. Directed differences on the RR8 image, in RR11 coordinates."""
from itertools import product
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

here = Path(__file__).resolve().parent
rr11 = here.parent/'rr11'
lib = run_path(str(rr11/'construct.py'))
grid, R, F, units = (lib[k] for k in ('grid','R','F','units'))
short = lib['parse']((rr11/'rows.txt').read_text().splitlines()[-3])


def add(row,p,v):
    row[p] = (row.get(p,0)+v)%3
    if not row[p]:
        del row[p]


def move(p,h):
    q = list(p)
    q[14],q[29] = (p[14]+h)%3,(p[29]-h)%3
    return tuple(q)


def stencil(b):
    # C=1. Build both sign halves at once, with center zero in u.
    row = {}
    for x,t in product(units,repeat=2):
        u = (x*t)%3
        for s,w in product(units,F):
            m = (w if s==1 else -b-w)%3
            if not m:
                continue
            intercept = (-x if s==1 else -x*w*w)%3
            p, = (p for p in R if p[0]==x and p[15]==x*s%3 and
                  p[20]==x*w%3 and p[11]==0 and p[14]==u and
                  (p[29]+u)%3==intercept)
            add(row,p,-m*t)
        for d in units:
            y = int(d==b)
            z = (0,x*y%3,0,0,0,0,0,(-x*(1+y)-u)%3)
            add(row,grid[x,x*d%3,z],d*t)
    return row


def witness(a,b,c):
    if c:
        row = stencil(b*c%3)
        if a:
            for p,v in short.items():
                add(row,p,2*a*c*v)
        return {p:c*v%3 for p,v in row.items()}
    if b:
        return {move(p,2*a*b):b*v%3 for p,v in lib['twenty']().items()}
    return {p:2*v%3 for p,v in short.items()}


if __name__=='__main__':
    for abc in product(F,repeat=3):
        if next(filter(bool,abc),0)==1:
            lib['lib']['emit'](witness(*abc))
