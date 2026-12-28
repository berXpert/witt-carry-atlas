"""Run from review7. Sparse rows for early stops, K2 for eligible stops."""
import sys
from pathlib import Path
from itertools import product
import json
sys.path[:0]=['../../blocks','../../contact-class/k3']
from sparse import slots,rows,depth

if not __debug__:
    raise RuntimeError("enable assertions")

table=json.loads(Path('../../contact-class/k2/signed.json').read_text())
alphabet=table['alphabet']
assert alphabet==['11','12','21','22']
assert table['states'][142]==[None,[142]*4]

def stop(w):
    a,b=slots(w)
    if not b[0]:
        return None
    c,_=rows(a,b)
    d=depth(c)
    assert d is not None
    return d,c[d]

seen={}
for w in ('1211111121222','1211112121222','2122221212111','2122222212111'):
    a,b=slots(w)
    assert a[0]==b[0]
    for positive in range(2):
        q=table['start'][int(w[:5].translate(str.maketrans('12','01')),2)+32*positive]
        for j in range(5,len(w),2):
            q=table['states'][q][1][alphabet.index(w[j:j+2])]
        assert q==142
    answers={''.join(p):stop(w+''.join(p)) for n in (1,2)
             for p in product(alphabet,repeat=n)}
    assert seen.setdefault(b[0],answers)==answers
for x,answers in sorted(seen.items()):
    print('sign',x,'one pair',[answers[p] for p in alphabet],'1122',answers['1122'])
assert seen[2]['1122']==(2,2) and seen[1]['1122']==(1,2)
