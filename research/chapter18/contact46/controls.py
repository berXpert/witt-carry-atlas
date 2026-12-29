"""Validate sign readings before appending the pair on the earlier ghost sample."""
from classes import sys,canonical,reverse,predict
from compare import inputs
from collections import Counter
counts=Counter()
for w,(k,E,R) in inputs(sys.argv[1]):
    u=canonical(k,E,R)
    k,e,v=min(u,reverse(u))
    b=predict(k,dict(v))
    assert b==0 or b==int(w[-13])
    counts[k,bool(b)]+=1
assert sum(counts.values())==16
print(sorted(counts.items()))
