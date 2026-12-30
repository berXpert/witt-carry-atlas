"""Read Cycle 38 parents in Cycle 37 tree order."""
import sys
from collections import Counter, defaultdict
from itertools import product

sys.path.insert(0, '../../contact38')
from abstract import law

suffixes = []
for b,a,c,p,q in product((1,2),repeat=5):
    s = (b-a-p)%3
    if s:
        children = tuple(law(b,a,c,p,q,3-s,j) for j in (1,2))
        suffixes.append((3-b,s,children))
assert len(suffixes)==24

counts = Counter()
keys = [defaultdict(set) for _ in range(4)]
with open(sys.argv[1],'rb') as data:
    for _ in range(320*32):
        for x,s,children in suffixes:
            X,S,trit,k,head,r,v = data.read(7)
            assert (X,S)==(x,s)
            counts[k,r,v]+=1
            answer = trit,children
            keys[0][x,s,k,r,v].add(answer)
            keys[1][x,s,k,r].add(answer)
            keys[2][x,s,k,r,head if k==196 else 0].add(answer)
            keys[3][x,s,k,head if k%2==0 else 0,r==72].add(answer)
    assert not data.read()
print('k (197 pools larger) | degree (109 clipped) | trit | parents')
for key,n in sorted(counts.items()):
    print(*key,n)
for name,table in zip(['signed F','order','order + H trit at 196','H head + below 108'],keys):
    print(name,sorted(Counter(map(len,table.values())).items()))
    if table is keys[1]:
        for key,answers in sorted(table.items()):
            if len(answers)>1:
                print(key,sorted(answers))
assert all(len(v)==1 for i in (0,2) for v in keys[i].values())
assert [k for k,v in keys[1].items() if len(v)>1]==[(2,1,196,108)]
assert any(len(v)>1 for v in keys[3].values())

# Compress the observed lookup by intervals of k.
lookup = {}
for (x,s,k,r,v),answers in keys[0].items():
    band = 197 if k==197 else 196 if k==196 else 188 if k>=188 else 152
    key = x,s,band,r,v
    answer, = answers
    assert lookup.setdefault(key,answer)==answer
print('x s band degree trit | H[2268] | children j=1,2')
for key,(t,hits) in sorted(lookup.items()):
    print(*key,'|',t,'|',*hits)
