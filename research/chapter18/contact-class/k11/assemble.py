"""Rebuild exact keys from the verified positive extension of K10."""
from precision import inputs,np,words,table,save,contact,sys
from build import directions,test
from collections import defaultdict,Counter
from pathlib import Path
import json
import four


def build(R,out):
    groups=defaultdict(dict)
    split=[defaultdict(set) for _ in range(3)]
    for i,p in enumerate(words(9)):
        seen=set()
        for z,r in enumerate(R[:,i]):
            ab=r[:93].tobytes()+r[324:417].tobytes()
            if (bool(z),ab) in seen:
                continue
            seen.add((bool(z),ab))
            A,B=inputs(R,p,z)
            key=save(*inputs(R,p,min(1,z)),True)[1]
            old=contact.save(A,B)
            assert old==table()['smallStates'][key][0]
            assert groups[key[:6]].setdefault(ab,key)==key
            for d,k in zip(split,(old,four.measure(A,B),contact.measure(A,B))):
                d[k].add(key)
    for g in split:
        print('multiplicities',sorted(Counter(map(len,g.values())).items()))
    lookup={k:next(iter(v)) for k,v in split[2].items() if len(v)==1}
    assert len(lookup)==len(split[2]) and set(lookup.values())==set(table()['smallStates'])
    print('full cuts',sum(map(len,groups.values())),'ratios',len(groups),'states',len(set(lookup.values())))
    D=directions(groups,True)
    assert len(D)==6343
    print('directions',len(D),'K9 misses',len(test(D,four.columns,4)))
    bad=test(D,four.columns,4)
    assert np.flatnonzero(bad.all(0)).tolist()==[11,13]
    covers=0
    for line in Path('k8/covers.txt').read_text().splitlines():
        cols=dict(tuple(map(int,t.split('='))) for t in line.split())
        if len(cols)!=10:
            continue
        if D[:,list(cols)].any(1).all():
            covers+=1
            if 18 in cols:
                cols={21:1,13:3,22:9,14:27,15:67,11:81,10:189,1:132,20:237,18:115}
            assert not len(test(D,[cols.get(i,0) for i in range(23)],5))
    print('surviving covers',covers)
    Path(out).write_text(json.dumps(lookup,sort_keys=True,indent=1)+'\n')


if __name__=='__main__':
    build(np.fromfile(sys.argv[1],'u1').reshape(320,512,648),sys.argv[2])
