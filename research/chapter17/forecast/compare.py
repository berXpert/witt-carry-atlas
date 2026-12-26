"""Compare the frozen output to the independent signed ledger."""
from collections import Counter
from pathlib import Path
import sys

pred={}
for line in Path(sys.argv[1]).read_text().splitlines()[5:]:
    u,v,*ks=line.split()
    pred[u,v]=list(map(int,ks))
actual={}
for line in Path(sys.argv[2]).read_text().splitlines():
    u,v,*entries=line.split()
    d={int(k):int(x) for k,x in (item.split(',') for item in entries)}
    assert u<v and (u,v) not in actual and len(d)==4 and list(d)==sorted(d)
    actual[u,v]=d

def stats(rows):
    return [max(list(d)[i] for d in rows.values()) for i in range(4)]
print('forecast',len(pred),stats(pred))
print('observed',len(actual),stats(actual))
print('shared pairs',len(pred.keys()&actual.keys()))
assert all(pred[p]==list(actual[p]) for p in pred.keys()&actual.keys())
for a,b in [(actual,pred),(pred,actual)]:
    missing=sorted(a.keys()-b.keys())
    print('exclusive',len(missing))
    if missing:
        pair=missing[0]
        print(*pair,a[pair])
        print('shared digits',sorted(Counter(next(i for i in range(20) if x[i]!=y[i])
                                                  for x,y in missing).items()))
assert all(len(t)==4 and max(t)<=80676 for t in pred.values())
assert len(pred)==3107 and len(actual)==4577
assert pred.keys()<=actual.keys()
assert stats(pred)==stats(actual)==[80136,80352,80514,80568]
print('last missed fourth',max(max(actual[p]) for p in actual.keys()-pred.keys()))

# Columns of a linear check matrix. Omitted degrees have zero columns.
designs={
    80136:{79704:'0111',80028:'1011',80082:'1102',78732:'1120',80136:'1212',
           79866:'0011',79218:'0011',77274:'0001'},
    80244:{78732:'111',80190:'012',80244:'011',79704:'102',80109:'012',80217:'001'},
    80271:{78732:'111',79704:'222',80109:'111',80217:'111',80271:'111'},
    80352:{79947:'11',80352:'11'},
    80514:{80514:'1'}
}


def directions(k):
    return {tuple((i,(v*next(iter(d.values())))%3) for i,v in d.items() if i<=k)
            for d in actual.values() if max(d)>k}


from itertools import product
for k,H in designs.items():
    n=len(next(iter(H.values())))
    assert max(H)<=k
    ds=directions(k)
    assert all(len(d)+sum(sum(int(H[i][j])*v for i,v in d if i in H)%3!=0
                           for j in range(n))>=4 for d in ds)
    image={tuple(sum(a*int(c[j]) for a,c in zip(x,H.values()))%3 for j in range(n))
           for x in product(range(3),repeat=len(H))}
    rank=next(j for j in range(n+1) if 3**j==len(image))
    print('cutoff, directions, checks, design rank',k,len(ds),n,rank)

# A three-row linear map cannot separate both axes three times and both
# of their signed sums twice. These four directions persist through 80243.
x,y=78732,80028
for k in [80136,80243]:
    assert {((x,1),),((y,1),),((x,1),(y,1)),((x,1),(y,2))} <= directions(k)

# Exhaust the active degrees immediately before a repeated check works.
ds=directions(80270)
indices=sorted({i for d in ds for i,v in d})
rows=[[(indices.index(i),v) for i,v in d] for d in ds]
assert not any(all(sum(c[i]*v for i,v in row)%3 for row in rows)
               for c in product(range(3),repeat=len(indices)))
print('no common linear separator through 80270 on',len(indices),'active degrees')
