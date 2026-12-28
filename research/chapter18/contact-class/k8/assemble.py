"""Generate both decoders and check all minimum coordinate sets."""
import sys
sys.path[:0]=['k5','k7','k6']
from data import words,slots,ratio
from build import directions,test
import contact,decoder
from collections import defaultdict,Counter
from itertools import combinations
from pathlib import Path
import numpy as np
import json

if not __debug__:
    raise RuntimeError('enable assertions')


def covers(D,n):
    forced=set(np.flatnonzero(D[np.count_nonzero(D,axis=1)==1].any(0)))
    rest=set(range(23))-forced
    for i in range(len(forced),n+1):
        good=set()
        for extra in combinations(rest,i-len(forced)):
            support=tuple(sorted(forced.union(extra)))
            if D[:,support].any(1).all():
                good.add(support)
        assert i==n or not good
    seen=set()
    for line in Path('k8/covers.txt').read_text().splitlines():
        code=dict(tuple(map(int,x.split('='))) for x in line.split())
        if len(code)!=n:
            continue
        assert all(0<v<243 for v in code.values())
        assert not len(test(D,[code.get(i,0) for i in range(23)],5))
        seen.add(tuple(sorted(code)))
    assert good and good==seen
    print('directions',len(D),'minimum support',n,'covers',len(good))


def build(path,answers,out):
    R=np.fromfile(path,dtype='uint8').reshape(320,512,648)
    hits=defaultdict(dict)
    for w,v in json.loads(Path(answers).read_text()).items():
        for z in (0,1):
            assert v[z][1] in (1,2)
            hits[w[:9],z][w[9:]]=v[z]
    groups=defaultdict(dict)
    classes=defaultdict(list)
    four,five,states,series={},{},{},{}
    split=[defaultdict(set) for _ in range(3)]
    for i,p in enumerate(words(9)):
        x,r=ratio(*slots(p),11)
        full=''.join(map(str,(x,*r)))
        name=full[:6]
        assert series.setdefault(name,full)==full
        seen=set()
        for z,row in enumerate(R[:,i]):
            a,b=row[:93].tobytes(),row[324:417].tobytes()
            if (bool(z),a,b) in seen:
                continue
            seen.add((bool(z),a,b))
            A,B=bytes(162)+a,bytes(324)+b
            k4=contact.measure(A,B,False)
            k5=contact.measure(A,B)
            old=decoder.save(A,B)
            assert name==k4[:6]==k5[:6]==old[:6]
            assert four.setdefault(k4,old)==old
            label=[old,hits[p,int(z>0)]]
            assert groups[name].setdefault(a+b,label)==label
            if label not in classes[name]:
                classes[name].append(label)
            j=classes[name].index(label)
            assert j<9
            saved=name+str(j//3)+str(j%3)
            states[saved]=label
            assert five.setdefault(k5,saved)==saved
            for d,key in zip(split,[old,decoder.observe(A,B),k4]):
                d[key].add(saved)
    print('K7 four keys',len(four),'K8 five keys',len(five))
    print('classes',len(states),sorted(Counter(map(len,classes.values())).items()))
    print('split keys and max multiplicity',[(sum(len(v)>1 for v in d.values()),
                                              max(map(len,d.values()))) for d in split])
    D=directions(groups,False)
    assert len(D)==4747 and not len(test(D,contact.four,4))
    covers(D,9)
    D=directions(groups,True)
    covers(D,10)
    bad=test(D,contact.four,4)
    assert len(bad)==18 and ((bad[:,[6,17,18]]@[1,1,2])%3).all()
    for i in range(23):
        assert not bad[:,i].all()
        for j in range(i):
            for c in (1,2):
                assert not ((bad[:,i]+c*bad[:,j])%3).all()
    print('old four unresolved',len(bad))
    for name,full in series.items():
        silent={t for t in words(12) if contact.negative(full,t) is None}
        assert all(set(h)==silent for _,h in classes[name])
    Path(out).write_text(json.dumps(dict(four=four,five=five,states=states,series=series),
                                    sort_keys=True)+'\n')


if __name__=='__main__':
    build(*sys.argv[1:])
