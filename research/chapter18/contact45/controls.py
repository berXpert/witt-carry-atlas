"""Replay sixteen cycle 43 ghost jets under both orientations."""
from labels import reverse,canonical,sys
from compare import inputs
from itertools import combinations
from collections import Counter

data=list(inputs(sys.argv[1]))
assert len(data)==16
records=[]
for w,(k,e,q) in data:
    b,j=int(w[-13]),int(w[-7])
    u=canonical(k,e,q)
    v=canonical(k,{i:a*(-1)**((i+k)%2)%3 for i,a in e.items()},
                {i:a*(-1)**(i%2)%3 for i,a in q.items()})
    assert v==reverse(u) and reverse(v)==u
    records.append((min(u,v),-b*j%3))
assert all(a!=b or x==y for (a,x),(b,y) in combinations(records,2))
print(len(records),len(set(records)))
