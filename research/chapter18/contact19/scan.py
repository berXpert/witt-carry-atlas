"""Reuse the cycle 18 delayed triple and slot test on full zero-prefix rows."""
from collections import Counter
from pathlib import Path
from runpy import run_path
import sys

if not __debug__:
    raise RuntimeError('enable assertions')
previous=run_path('../contact18/scan.py')
api=previous['api']
compatible=previous['compatible']
isolated=previous['isolated']
delay=previous['delay']


def seven():
    for i,(w,a,b) in enumerate(run_path('../realize/predict.py')['collect']()):
        yield i//128,w,a,b
    assert i+1==78*128


def nine():
    for z in range(403):
        data=(Path(sys.argv[1])/str(z)).read_bytes()
        assert len(data)==512*1373
        for i in range(512):
            rec=data[i*1373:(i+1)*1373]
            yield z,format(i,'09b').translate(str.maketrans('01','12')),rec[229:882],rec[882:]


for j,source in [(3,seven),(4,nine)]:
    h=3**j
    selected={w:(b[0],compatible(a,b)) for w,a,b in api['histories'](j)
              if b[0] and compatible(a,b)}
    counts=Counter()
    hits=Counter()
    for z,w,a,b in source():
        if j==3:
            counts['derivative',next(i for i,c in enumerate(a) if i%3 and c)]+=1
            assert next(i for i,c in enumerate(a) if i%3 and c)<=41
        if w not in selected:
            continue
        s,(x,g)=selected[w]
        assert b[0]==s
        u=delay((a[:2*h+2],b[:2*h+2]),h,s)
        assert not any(u[:3*h])
        if not u[3*h]:
            counts['later',next(i for i,c in enumerate(u) if c)]+=1
            continue
        counts['central',3*h]+=1
        for n in isolated(u[3*h:4*h],h,g,x):
            if n:
                assert j==3 and n==1 and z==0 and w in ('1222121','1222221')
            else:
                assert u[-2]
            hits[w,n,u[-2],u[-1]]+=1
            if hits[w,n,u[-2],u[-1]]==1:
                print('example',z,w,n,u[-2:])
    print(j,sorted(counts.items()),sorted(hits.items()))
