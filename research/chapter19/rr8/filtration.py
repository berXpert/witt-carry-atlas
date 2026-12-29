"""Filtered ranks of the full evaluation space and its six RR8 targets."""
from itertools import product
from pathlib import Path
from runpy import run_path
import sys
from planes import targets

if not __debug__:
    raise RuntimeError("enable assertions")

lib = run_path(str(Path(__file__).resolve().parents[1]/'rr3/moments.py'))
times,insert = lib['times'],lib['insert']


def mask(col):
    return tuple(int(''.join('1' if t==k else '0' for t in reversed(col)),2) for k in (1,2))


def analyze(label,rows):
    n = len(rows)
    one = (1<<n)-1,0
    coords = {1:one}
    for col in zip(*(p for p,t in rows)):
        insert(coords,mask(col))
    tests = [mask(col) for col in zip(*(t for p,t in rows))]
    total = {}
    for t in tests:
        insert(total,t)
    basis = {1:one}
    layer = [one]
    print(label,'points',n,'target rank',len(total),flush=True)
    for d in range(5):
        if d:
            added = []
            for c in list(coords.values())[1:]:
                for v in layer:
                    if insert(basis,times(c,v)):
                        added.append(basis[next(reversed(basis))])
            layer = added
        span = basis.copy()
        independent = [j for j,t in enumerate(tests) if insert(span,t)]
        print(d,'evaluation',len(basis),'target intersection',len(total)-len(independent),
              'quotient columns',independent,flush=True)


rows = []
for line in Path(sys.argv[1]).read_text().splitlines():
    p,h,l,n = line.split()
    rows.append((tuple(map(int,p)),targets(int(h),int(l))))
for x,s in product((1,2),repeat=2):
    analyze((x,s),[(p,t) for p,t in rows if (p[0],p[15])==(x,s)])
analyze('pooled',rows)
