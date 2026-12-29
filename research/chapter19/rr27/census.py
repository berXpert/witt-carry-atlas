"""Rebuild raw 54 keys, project 51, and select the horizontal witness."""
from collections import Counter, defaultdict
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=3:
    raise SystemExit('usage: python3 -B census.py ghost output-directory')
root = Path(__file__).resolve().parents[1]
out = Path(sys.argv[2])
audit = run_path(str(root/'rr25/review/check.py'))
G,R = audit['census']()
_,parents = audit['project'](G,R,24,False)
assert len(G)==972 and all(p[23]==(p[31]-p[35])%3 and not p[47] for p in G)
assert len(R)==len({p[:-2] for p in R})==2520
fibers = defaultdict(dict)
for p in R:
    q = audit['parent'](p,24)[:-2]
    a = (-p[23]-p[35]+p[31])%3
    b = (p[47]-a)%3
    fibers[q][a,b] = p[:-2]
assert len(fibers)==len(parents)==720
assert set(fibers)=={q[:-2] for q in parents}
lines = {p:tuple(b for b in range(3) if all((a,b) in F for a in range(3)))
         for p,F in fibers.items()}
print('available b by parent',sorted(Counter(lines.values()).items()))


def key(p):
    return ''.join(map(str,p))


(out/'51.txt').write_text(''.join(key(p)+'\n' for p in sorted(fibers)))
W = {bytes(map(int,s)) for s in (root/'rr26/witness.txt').read_text().splitlines()}
assert len(W)==192 and all(0 in lines[p] for p in W)
witness = sorted(fibers[p][a,0] for p in W for a in range(3))
assert len(set(witness))==576
(out/'54.txt').write_text(''.join(key(p)+'\n' for p in witness))
print('raw sites',len(R),'parents',len(fibers),'horizontal witness',len(witness))
(out/'pairs.txt').write_text(''.join(key(p)+key(pair)+'\n'
    for p in sorted(fibers) for pair in sorted(fibers[p])))
