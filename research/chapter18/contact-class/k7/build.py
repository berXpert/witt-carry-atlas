"""Build K7, regenerate the two projective direction sets and check witnesses."""
import sys
sys.path[:0]=['k6','k5']
from data import words,slots,ratio
from lookup import measure,store
import linear
import decoder
from sparse import rows,depth
from collections import defaultdict,Counter
from itertools import combinations,product
from pathlib import Path
import numpy as np
import json

if not __debug__:
    raise RuntimeError('enable assertions')


def directions(groups,extended):
    diffs=[]
    for g in groups.values():
        for (a,v),(b,w) in combinations(g.items(),2):
            if (v!=w if extended else v[0]!=w[0]):
                diffs.append((np.frombuffer(a,np.uint8).astype(np.int16)-np.frombuffer(b,np.uint8))%3)
    D=np.array(diffs)
    active=np.flatnonzero(D.any(0))
    assert active.tolist()==[i-162 for i in linear.Acols]+[i-324+93 for i in linear.Bcols]
    D=D[:,active]
    return np.unique(D*D[np.arange(len(D)),D.astype(bool).argmax(1),None]%3,axis=0)


def test(d,forms,width):
    M=np.array(forms)[:,None]//(3**np.arange(width))%3
    return d[~(d@M%3).any(1)]


def build(path,answers,tmp):
    tmp=Path(tmp)
    R=np.fromfile(path,dtype='uint8').reshape(320,512,648)
    hits=defaultdict(dict)
    for w,v in json.loads(Path(answers).read_text()).items():
        for z in (0,1):
            hits[w[:9],z][w[9:]]=v[z]
    classes=defaultdict(list)
    groups=defaultdict(dict)
    inputs,states,series={},{},{}
    controls=defaultdict(set)
    for i,p in enumerate(words(9)):
        x,r=ratio(*slots(p),10)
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
            code=measure(A,B)
            old=store(code)
            key=decoder.observe(A,B)
            assert key[:6]==old[:6]==name
            label=[old,hits[p,int(z>0)]]
            assert groups[name].setdefault(a+b,label)==label
            if label not in classes[name]:
                classes[name].append(label)
            j=classes[name].index(label)
            assert j<9
            saved=name+str(j//3)+str(j%3)
            states[saved]=label
            assert inputs.setdefault(key,saved)==saved
            controls[old].add(saved)
    print('labels',len(states),'histogram',sorted(Counter(map(len,classes.values())).items()))
    assert max(map(len,controls.values()))==5
    print('inputs',len(inputs),'max splits',max(map(len,controls.values())))
    assert len(states)==216 and len(series)==118
    for name,full in series.items():
        silent=set()
        for t in words(10):
            if decoder.negative(full,t) is None:
                silent.add(t)
        assert all(set(h)==silent for _,h in classes[name])
    parents=['1211111121222','1211112121222','2122221212111','2122222212111']
    outputs=defaultdict(set)
    for p in parents:
        x,s=slots(p)[0][0],slots(p)[1][0]
        v=[]
        for t in words(6):
            A,B=slots(p+t)
            result='nontie'
            if B[0]:
                c=rows(A,B)[0]
                j=depth(c)
                assert j is not None
                result=(-3**(9-j),c[j])
            name=''.join(map(str,(x,*ratio(*slots(p[:9]),4)[1])))
            assert result==decoder.negative(series[name],p[9:]+t)
            v.append(result)
        outputs[s].add(tuple(v))
    assert all(len(v)==1 for v in outputs.values())
    print('D7 nineteen-unit vectors per sign',list(map(len,outputs.values())))
    for u,v in [('1111211111121122111','1111211121121122111'),
                ('1121112212112122112','1121221112112122112')]:
        values=[]
        for w in (u,v):
            row=R[0,int(w[:9].translate(str.maketrans('12','01')),2)]
            A,B=bytes(162)+row[:93].tobytes(),bytes(324)+row[324:417].tobytes()
            values.append([store(measure(A,B)),linear.observe(A,B),hits[w[:9],0][w[9:]]])
        assert u[9:]==v[9:] and values[0][2]!=values[1][2]
        print(u,v,values)
    for ext,count in [(False,3648),(True,4747)]:
        D=directions(groups,ext)
        assert len(D)==count
        np.savetxt(tmp/str(count),D,fmt='%d')
        if not ext:
            columns=np.zeros(23,dtype=int)
            columns[[12,6,15,13,14,1,9,7,22,20]]=[1,3,2,9,18,27,1,15,26,24]
            assert not len(test(D,columns,4))
        else:
            bad=test(D,linear.columns,4)
            assert len(bad)==20
            for n in range(1,5):
                coeff=np.array([(1,*a) for a in product((1,2),repeat=n-1)]).T
                for support in combinations(range(23),n):
                    assert not (bad[:,support]@coeff%3).all(axis=0).any()
            assert ((bad[:,[2,10,11,14,15]]@[1,1,2,2,2])%3).all()
            columns=np.zeros(23,dtype=int)
            columns[[10,22,13,2,14,12,15,11,20]]=decoder.columns
            assert not len(test(D,columns,5))
    (tmp/'table.json').write_text(json.dumps(dict(inputs=inputs,states=states,series=series),
                                               sort_keys=True)+'\n')


if __name__=='__main__':
    build(*sys.argv[1:])
