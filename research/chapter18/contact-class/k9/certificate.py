"""Regenerate the directions from all K6 rows and K8 labels."""
import sys
sys.path[:0]=['k8','k7','k5','k6']
import four,contact
from build import directions
from collections import defaultdict
from pathlib import Path
import numpy as np
import json

if not __debug__:
    raise RuntimeError('enable assertions')


def generate(path,out):
    R=np.fromfile(path,dtype='uint8').reshape(320,512,648)
    groups=defaultdict(dict)
    lookup={}
    for i in range(512):
        seen=set()
        for row in R[:,i]:
            a,b=row[:93].tobytes(),row[324:417].tobytes()
            if (a,b) in seen:
                continue
            seen.add((a,b))
            A,B=bytes(162)+a,bytes(324)+b
            old=contact.save(A,B)
            key=four.measure(A,B)
            assert key[:6]==old[:6] and lookup.setdefault(key,old)==old
            assert groups[old[:6]].setdefault(a+b,old)==old
    assert set(lookup.values())==set(contact.table()['states'])
    D=directions(groups,True)
    M=np.array(four.columns)[:,None]//3**np.arange(4)%3
    counts=[int(np.count_nonzero(~(D@M[:,:k]%3).any(1))) for k in range(5)]
    assert counts==[6201,1517,451,119,0]
    print('directions remaining',counts)
    print('ratios',len(groups),'measurements',len(lookup),'states',len(set(lookup.values())))
    Path(out).write_text(json.dumps(lookup,sort_keys=True,indent=1)+'\n')


if __name__=='__main__':
    generate(*sys.argv[1:])
