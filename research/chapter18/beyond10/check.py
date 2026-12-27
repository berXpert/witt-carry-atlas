"""Independent ghost evaluation after all sparse comparisons cancel."""
from collections import Counter
from pathlib import Path
from runpy import run_path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
rec=run_path(str(root/"support/check.py"))
api=run_path(str(root/"nine/check.py"))
power,mul=api["power"],api["mul"]
for level,count in ((6,4),(7,56)):
    m=3**level
    n=m+244
    quiet={w:b[0] for w,a,b in rec["histories"](level)
           if b[0] and rec["first"](a,b) is None}
    assert len(quiet)==count
    totals=Counter()
    print("word trigger excess-over-15m lead-trit")
    for w,(a,b) in api["load"](sys.argv[1],{w:4*m+n-1 for w in quiet}):
        s=quiet[w]
        assert not any(a[:2*m]) and not any(b[:4*m]) and a[2*m] and b[4*m]==s
        g=[s*x%3 for x in a[2*m:2*m+n]]
        e=[(s*x-y)%3 for x,y in zip(b[4*m:],power(g,2))]
        assert not any(e[:2*m//3])
        h=[(x+y)%3 for x,y in zip(power(g,7),mul(power(g,5),e))]
        for i in range(0,n,3):
            h[i]=(h[i]+e[(2*m+i)//3])%3
        assert not any(h[:m])
        j=next((i for i in range(m,n) if h[i]),n)
        totals[j-m]+=1
        print(w,s,j-m,h[j] if j<n else "unresolved")
    assert sum(totals.values())==count
    print("level",level,"counts",sorted(totals.items()))
