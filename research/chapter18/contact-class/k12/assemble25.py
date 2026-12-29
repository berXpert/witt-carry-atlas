from boundary import *
from data import ratio
from build import directions,test
from collections import defaultdict
import four,contact


def build(R,D,out,conflicts):
    hits=defaultdict(dict)
    for w,v in D.items():
        for z in (0,1):
            hits[w[:9],z][w[9:]]=v[z]
    groups=defaultdict(dict)
    keys,states,series={},{},{}
    classes=defaultdict(list)
    splits=[defaultdict(set) for _ in range(3)]
    origins={}
    for i,p in enumerate(words(9)):
        x,a=ratio(*slots(p),13)
        full=''.join(map(str,(x,*a)))
        name=full[:6]
        assert series.setdefault(name,full)==full
        seen=set()
        for z,row in enumerate(R[:,i]):
            ab=row[:93].tobytes()+row[324:417].tobytes()
            if (bool(z),ab) in seen:
                continue
            seen.add((bool(z),ab))
            A,B=inputs(R,p,z)
            old=save(A,B)
            assert old[:6]==name
            label=[old,hits[p,min(z,1)]]
            if label not in classes[name]:
                classes[name].append(label)
            j=classes[name].index(label)
            assert j<9
            key=name+str(j//3)+str(j%3)
            assert groups[name].setdefault(ab,label)==label
            states[key]=label
            origins.setdefault(key,(p,z))
            obs=contact.measure(A,B)
            for bucket,k in zip(splits,(old,obs,ab)):
                bucket[k].add(key)
            assert keys.setdefault(obs,key)==key
    for d in splits:
        print('multiplicities',sorted(Counter(map(len,d.values())).items()))
    print('states',len(states),'largest fiber',max(map(len,classes.values())))
    for old,choices in sorted(splits[0].items()):
        if len(choices)>1:
            a,b=sorted(choices)
            h,g=states[a][1],states[b][1]
            assert h.keys()==g.keys()
            t=min(t for t in h if h[t]!=g[t])
            print('split',old,origins[a],origins[b],t,h[t],g[t])
    prev=directions(groups,False)
    D=directions(groups,True)
    assert len(prev)==6343
    np.savetxt(conflicts,prev,fmt='%d')
    bad=test(D,four.columns,4)
    print('directions',len(D),'K9 misses',len(bad),'single repairs',np.flatnonzero(bad.all(0)).tolist())
    for line in Path('k8/covers.txt').read_text().splitlines():
        m=dict(tuple(map(int,t.split('='))) for t in line.split())
        if len(m)!=10:
            continue
        if 18 in m:
            m={21:1,13:3,22:9,14:27,15:67,11:81,10:189,1:132,20:237,18:115}
        print('support',sorted(m),'covers',bool(D[:,list(m)].any(1).all()),'misses',len(test(D,[m.get(i,0) for i in range(23)],5)))
    Path(out).write_text(json.dumps(dict(keys=keys,states=states,series=series),sort_keys=True,separators=(',',':'))+'\n')


if __name__=='__main__':
    build(np.fromfile(sys.argv[1],'u1').reshape(320,512,648),json.loads(Path(sys.argv[2]).read_text()),*sys.argv[3:])
