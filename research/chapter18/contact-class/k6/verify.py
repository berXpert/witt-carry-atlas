import sys
sys.path.insert(0,'k5')
from data import words,quiet,slots,state,ratio
from lookup import tables,measure
from collections import Counter
import numpy as np
import subprocess
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError('enable assertions')


def run(path,exe,ghosts=None):
    R=np.fromfile(path,dtype='uint8').reshape(-1,512,648)
    print('rows',R.shape)
    base=list(words(9))
    assert R.shape==(320,512,648)
    if ghosts:
        old=json.loads(Path(ghosts).read_text())
        for z in range(5):
            for i,w in enumerate(base):
                g=old['0'*z+w]
                assert R[z,i].tobytes()==bytes.fromhex(g['a'])[162:486]+bytes.fromhex(g['b'])[324:648]
    lookup,_=tables()
    seen=set()
    suffixes={p:[] for p in base}
    for n in (13,15,17):
        for w in words(n):
            if quiet(*slots(w)):
                suffixes[w[:9]].append(w[9:])
    tests={}
    uses=Counter()
    for i,p in enumerate(base):
        x,r=ratio(*slots(p),9)
        full=''.join(map(str,r))
        previous=None
        for z,row in enumerate(R[:,i]):
            reading=row[:93].tobytes()+row[324:417].tobytes()
            if not z or z==1 or reading!=previous:
                key=measure([0]*162+list(row[:93]),[0]*324+list(row[324:417]))
                seen.add(key)
                assert lookup['series'][key[:6]]==full
                q,early=lookup['outputs'][lookup['readings'][key]]
                assert q==state(p,z) and sorted(early)==sorted(suffixes[p]),(p,z,q,state(p,z))
                previous=reading
            for t,out in early.items():
                uses[len(t)]+=1
                # An error at centered offset 243 can be ignored below it.
                if out[0]>=243:
                    assert len(t)==8 and int(t[5])*slots(p+t[:6])[1][0]%3==2
                rec=(row.tobytes(),t)
                assert tests.setdefault(rec,out)==out
    assert seen==set(lookup['readings']) and uses=={4:1280,6:17920,8:85760}
    print('K5 keys',len(seen),'of',len(lookup['readings']),'silent cases',sorted(uses.items()),'distinct',len(tests))
    trits=bytes.maketrans(bytes(range(3)),b'012')
    data=b''.join(row.translate(trits)+b' '+t.encode()+b'\n' for row,t in tests)
    ans=subprocess.check_output([exe],input=data).splitlines()
    assert len(ans)==len(tests)
    for line,expected in zip(ans,tests.values()):
        assert list(map(int,line.split()))==expected,(line,expected)
    print('all signed stops agree')


if __name__=='__main__':
    run(*sys.argv[1:])
