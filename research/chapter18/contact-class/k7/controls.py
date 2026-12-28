"""Check actual saved table and all branches at the new stop."""
import sys
sys.path[:0]=['k5','k6']
from data import words
from lookup import measure,store
import decoder
import json
import numpy as np
from pathlib import Path

if not __debug__:
    raise RuntimeError('enable assertions')

R=np.fromfile(sys.argv[1],dtype='uint8').reshape(320,512,648)
hits=json.loads(Path(sys.argv[2]).read_text())
checked=set()
for i,p in enumerate(words(9)):
    seen=set()
    for z,row in enumerate(R[:,i]):
        a,b=row[:93].tobytes(),row[324:417].tobytes()
        if (bool(z),a,b) in seen:
            continue
        seen.add((bool(z),a,b))
        A,B=bytes(162)+a,bytes(324)+b
        saved=decoder.save(A,B)
        old,early=decoder.table()['states'][saved]
        assert old==store(measure(A,B))
        for t,value in early.items():
            assert hits[p+t][int(z>0)]==value
        checked.add(saved)
assert checked==set(decoder.table()['states'])
for saved in sorted(checked):
    for t in words(10):
        v=decoder.decode(saved,t)
        if v!='nontie':
            u,c,j=v
            assert j==(9+u)/378 and c in (1,2)
            if u>=0:
                assert [int(u*19683),c]==decoder.table()['states'][saved][1][t]
print('checked',len(checked),'states with 1024 continuations each')
