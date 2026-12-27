"""Try shorter words from the stored representatives and remeasure via integer ghosts."""
from pathlib import Path
from runpy import run_path
import re
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
api=run_path(str(here.parent/"prefix/ties.py"))
load,first,power=(api[k] for k in ("load","first","power"))
jobs={}
for line in (here/"expected.txt").read_text().splitlines():
    if line.startswith("scale"):
        D=int(line.split()[1])
    elif line[0].isdigit():
        t,j,c,w=line.split()
        key=D,int(t),int(j),int(c)
        for k in range(1,9):
            trial=re.sub('0+',lambda s:s[0][:k],w.lstrip('0'))
            if len(trial)<=28:
                jobs.setdefault(key,[]).append(trial)
assert len(jobs) == sum(line[:1].isdigit() for line in (here/"expected.txt").read_text().splitlines())
rows=dict(load(sys.argv[1],{w:15*key[0]-1 for key,words in jobs.items() for w in words}))
for (D,t,j,c),words in jobs.items():
    for w in words:
        a,b=rows[w]
        if first(a)[0]!=6*D or first(b)!=(12*D,1 if t==1 else -1):
            continue
        g=[t*x%3 for x in a[6*D:9*D]]
        e=[(t*x-y)%3 for x,y in zip(b[12*D:],power(g,2,3))]
        p=power(g,7,3)
        q=power(g,5,3)
        H=power(e+[0]*(6*D),3,3)
        for i in range(3*D):
            H[6*D+i]=(H[6*D+i]+p[i]+sum(q[r]*e[i-r] for r in range(i+1)))%3
        if any(H) and first(H)==(j-18*D,first([-g[0]*c])[1]):
            print(D,t,j,c,w)
            break
    else:
        raise ArithmeticError((D,t,j,c))
