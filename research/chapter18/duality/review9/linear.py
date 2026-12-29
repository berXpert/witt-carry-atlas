"""Use the D8 census with the D7 orientation."""
import sys
sys.path.insert(0,'../orbit8')
from slots import census
from itertools import combinations,product

forms={
    7046:[{-1:1},{1368:1,1386:2}],
    7054:[{1363:1}],
    8036:[{-1:1,486:1,756:2}],
    8074:[{900:1,1080:1,1158:1}],
}

def read(record,f):
    return sum(record[k+2]*c for k,c in f.items())%3

D=census(sys.argv[1])
for i,fs in forms.items():
    rule={}
    for a,(r,_,_) in D[i].items():
        key=tuple(read(a,f) for f in fs)
        if i==7054:
            key=(int(bool(key[0])),)
        else:
            assert all(j<0 or j%2==0 for f in fs for j in f)
        assert rule.setdefault(key,r)==r
    assert len(set(rule.values()))>1
    print(i,len(D[i]),sorted(rule.items()))

A=D[7046]
pairs=[(a,b) for a,b in combinations(A,2) if A[a][0]!=A[b][0]]
def difference(j):
    return tuple((a[j+2]-b[j+2])%3 for a,b in pairs)
base=list(map(difference,(-1,1368,1386)))
span={tuple(sum(x*y for x,y in zip(c,v))%3 for v in zip(*base))
      for c in product(range(3),repeat=3)}
assert len(span)==27 and not any(all(v) for v in span)
assert all(difference(j) in span for j in range(-2,1387))
print('7046 cross-depth pairs',len(pairs),'difference vectors',len(span))
