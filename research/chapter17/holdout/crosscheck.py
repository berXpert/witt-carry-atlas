"""Separately replay the 18-digit rows with the Cycle 2 sparse recurrence."""
import sys
from pathlib import Path
from collections import defaultdict
from itertools import combinations
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'localization'))
from predict import family,first
rows=[]
for w,g,a in family(12,18):
    rows.append((a[17496:26785],w,g))
assert len(rows)==65536
rows.sort()
K=17496+max(first(a,b) for (a,_,g),(b,_,h) in zip(rows,rows[1:]) if g!=h)
assert K==26784
print('sparse recurrence endpoint',K,flush=True)
# Use rotating blocks of seven, independently of the C++ split.
for k in (26784,26730,26676):
    m=k-17496+1
    pairs=set()
    for r in range(4):
        groups=defaultdict(list)
        for a,w,g in rows:
            key=tuple(a[r*7+j:m:28] for j in range(7))
            groups[key].append((a,w,g))
        for group in groups.values():
            for (a,w,g),(b,v,h) in combinations(group,2):
                if g==h:continue
                x=int.from_bytes(a[:m],'little')^int.from_bytes(b[:m],'little')
                ds=[]
                while x and len(ds)<4:
                    j=((x&-x).bit_length()-1)//8
                    ds.append(j+17496)
                    x &= ~(255<<(8*j))
                if len(ds)<4:pairs.add((min(w,v),max(w,v),tuple(ds)))
    def parse(s):
        u,v,*tail=s.split()
        return u,v,tuple(map(int,tail[0].split(','))) if tail else ()
    expected=[parse(l) for l in open('pairs18-'+str(k))]
    assert len(pairs)==len(expected) and set(expected)==pairs
    print('all pairs and supports match',k,len(pairs),flush=True)
