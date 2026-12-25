"""Check and summarize all ten-digit splits using exact integer products."""
from math import log2
from pathlib import Path
from itertools import combinations
import sys


def labels(digits):
    return {''.join(c) for i in range(1,len(digits)+1) for c in combinations(digits,i)}


d={}
for line in sorted(Path(sys.argv[1]).read_text().splitlines()):
    key,*row=line.split()
    assert key not in d and len(row)==8
    d[key]=list(map(int,row))
assert set(d)==labels('123456789A')-{'123456789A'}
for key,v in d.items():
    complement=''.join(x for x in '123456789A' if x not in key)
    assert v[:2]+v[3:5]==d[complement][:2]+d[complement][3:5]
    assert v[5]>=v[3]
for s in Path(__file__).with_name('profiles.txt').read_text().splitlines():
    n,_,k,*r=s.split()
    if n=='10' and k in d:
        assert d[k]==list(map(int,r[:5]+r[6:9]))
best=3*9*27*81*82*28*10*4*2
assert {k for k,v in d.items() if v[5]==best}==labels('1234')
assert all(v[3]>=best for v in d.values())
print('size | endpoint minimum | colocated minimum | distinct minimum')
print('each triple: example, ties, base-two log cost')
for size in range(1,10):
    rows=[(k,v) for k,v in d.items() if len(k)==size]
    print(size,end='')
    for i in (2,3,5):
        x=min(v[i] for k,v in rows)
        hits=[k for k,v in rows if v[i]==x]
        print(' |',hits[0],len(hits),f'{log2(x):.5f}',end='')
    print()
print('gain tie loss',*[sum((v[5]>v[3])-(v[5]<v[3])==i for v in d.values()) for i in (-1,0,1)])
print('global optimum with distinct sites',sum(v[5]==best for v in d.values()))

# Independently compare the stored scalar ranks with the layout intervals.
base=Path(__file__).resolve().parents[1]
scalars={int(s.split()[0]):[1]+list(map(int,s.split('|')[1].split()))
         for s in (base/'late/results.txt').read_text().splitlines()}
for line in Path(__file__).with_name('profiles.txt').read_text().splitlines():
    length,_,key,*r=line.split()
    n=int(length)
    R,S,T=[list(map(int,row.split(','))) for row in r[-3:]]
    q=scalars[n]
    assert len(q)==len(R)==len(S)==len(T)==n+1
    assert all(min(x,y,z)>=w for x,y,z,w in zip(R,S,T,q))
    b=(n+1)//2
    if key not in ('single','both') and len(key)<b and n!=7:
        assert R[:len(key)]+T[len(key):b]+S[b:]==q
