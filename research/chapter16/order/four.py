"""Second audit of every pivot extension at four bits, without pruning."""
from chain import data
from itertools import combinations
P,D,M=data(4)
assert len(D)==19
options=sorted(set(D)-P)
by_distance={}
for k in range(len(options)+1):
    for G in combinations(options,k):
        S=P|set(G)
        mask=sum(1<<d for d in S)
        delta=min((x&mask).bit_count() for x in M)
        for target in range(2,delta+1):
            wins=by_distance.setdefault(target,[])
            if not wins or len(wins[0])==len(S):wins.append(S)
assert {k: (len(v[0]),len(v)) for k,v in by_distance.items()}=={2:(6,1),3:(9,6),4:(12,15)}
first,=by_distance[2]
assert not any(first<=B for B in by_distance[3])
print('one erasure',sorted(first))
for B in by_distance[3]:print('two erasures',sorted(B),'drop',sorted(first-B))
