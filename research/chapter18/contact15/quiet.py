"""Independent check against the original sparse recursion."""
from collections import Counter
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
api = run_path(str(here.parent/"support/check.py"))


def walk(w,A,B):
    if len(w)==23:
        if B[0]:
            yield w,B[0],api["first"](A,B)
        return
    for a in (1,2):
        for b in (1,2):
            yield from walk(w+str(a)+str(b),*api["step"](A,B,a,b))


counts = Counter()
silent = []
for c in (1,2):
    for w,s,j in walk(str(c),(3-c,),(c,)):
        counts[j] += 1
        if j is None:
            silent.append((w,s))
print(sum(counts.values()),counts[None],flush=True)
observed = [(w,int(s)) for w,s,r,h in map(str.split,(here/"expected.txt").read_text().splitlines())]
assert observed==silent
