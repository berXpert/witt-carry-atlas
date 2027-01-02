"""Check finite jet implications. Optional argument is the unpacked replay root."""
from pathlib import Path
import sys

def mul(a,b):
    assert len(a)==len(b)
    return [sum(a[i]*b[k-i] for i in range(k+1))%3 for k in range(len(a))]

def readout(v):
    v2=mul(v,v)
    v3=mul(v2,v)
    return [(-x)%3 for x in mul(mul(v3,v3),v)]

def recover(s):
    # Try all next trits. The derivative is nonzero at a unit.
    v=[]
    for x in s:
        (c,)=[a for a in range(3) if readout(v+[a])[-1]==int(x)]
        v.append(c)
    assert readout(v)==list(map(int,s))
    return v

def cube(v):
    return [0 if k%3 else v[k//3] for k in range(len(v))]

def silver(v):
    a=cube(v)
    return [(x-y+z)%3 for x,y,z in zip(v,a,cube(a))]

def sparse(v):
    return {i:x for i,x in enumerate(v) if x}

for source,seed,at36 in [('out184','11222',1),('other184log','11122',0)]:
    records={}
    if len(sys.argv)>1:
        records=dict(map(str.split,(Path(sys.argv[1])/source).read_text().splitlines()))
    units=[]
    for suffix,c in [('1',2),('222',1)]:
        w=seed+'11221122'+suffix
        raw=[0]*37
        raw[0],raw[18],raw[27],raw[36]=c,2,1,at36
        if records:
            assert list(map(int,records[w][:37]))==raw
        units.append(recover(raw))
    profile=[(x+y)%3 for x,y in zip(units[1],cube(units[0]))]
    assert sparse(profile)==({18:1,27:2,36:2} if at36 else {18:1,27:2})
    assert silver(profile)==profile
    profile+= [0]*18
    profile[54]=0 # arbitrary continuation, the difference at 54 is fixed
    assert (silver(profile)[54]-profile[54])%3==2
    print(seed, sparse(profile))
