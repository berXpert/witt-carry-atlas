#!/usr/bin/env python3
"""Verify all D13 candidate kernel lines using the compact certificate."""
import itertools, json, sys
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("d13-certificate.json")
doc=json.loads(p.read_text())
data=[(tuple(label),tuple(map(int,e)),b) for label,e,b in doc["data"]]
assert len(data)==320 and len({lab for lab,_,_ in data})==len(data)
assert len({(e,b) for _,e,b in data})==len(data)
assert {z for (z,_),_,_ in data}==set(range(80))
assert all(sum(z0==z for (z0,_),_,_ in data)==4 for z in range(80))
def norm(d):
    pivot=next(x for x in d if x)
    return ''.join(str(pivot*x%3) for x in d)
def between(i,j):
    return norm(tuple((a-b)%3 for a,b in zip(data[i][1],data[j][1])))
lines={''.join(map(str,v)) for v in itertools.product(range(3),repeat=7)
       if any(v) and next(x for x in v if x)==1}
assert len(lines)==1093
assert set(doc['witnesses'])==lines
for direction,(i,j,b) in doc['witnesses'].items():
    assert i<j and data[i][2]==data[j][2]==b
    assert between(i,j)==direction
bins=[]
for b in (0,1):
    ids=[i for i,(_,_,bit) in enumerate(data) if bit==b]
    covered={between(i,j) for i,j in itertools.combinations(ids,2)}
    bins.append((len(ids),len(covered)))
assert bins==[(118,1061),(202,1093)]
print("320 labels; witness for every kernel line; bin 1 alone covers all 1093")
