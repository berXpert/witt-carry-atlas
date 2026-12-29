"""Assemble the two proven domains, preserving the K2 signed answers."""
import sys
sys.path[:0]=['k9','k8','k7','k5']
import json
from pathlib import Path
from collections import Counter,defaultdict
from verify import read,run,group,pending,refine
from data import words,slots,ratio
from build import directions
import contact,four,support
import numpy as np

if not __debug__:
    raise RuntimeError('enable assertions')


def inputs(R,p,z):
    i=int(p[:9].translate(str.maketrans('12','01')),2)
    r=R[z,i]
    return bytes(162)+r[:93].tobytes(),bytes(324)+r[324:417].tobytes()


def initial(R,T,exe):
    a={}
    for p,g in group(T,9).items():
        i=int(p.translate(str.maketrans('12','01')),2)
        v=[r.tobytes().translate(bytes.maketrans(bytes(range(3)),b'012')) for r in R[:,i]]
        a.update(run(exe,v,g,9))
    return a


def layer(a,n,exe,path):
    g=group(pending(a) if a else T,n)
    rows=read(path,g,2,8*3**(n//2))
    for p,l in g.items():
        v=run(exe,rows[p],l,n)
        if n==11:
            a.update(v)
        else:
            refine(a,v)


def assemble(R,allz,small,out):
    assert set(allz)==set(small)==set(T) and not pending(small)
    tab={'series':{}}
    oldgroups=defaultdict(dict)
    for mode,a,n in [('all',allz,320),('small',small,2)]:
        hits=defaultdict(dict)
        for w,v in a.items():
            for z in (0,1):
                hits[w[:9],z][w[9:]]=v[z]
        states,lookup={},{}
        classes=defaultdict(list)
        split=[defaultdict(set) for _ in range(4)]
        for i,p in enumerate(words(9)):
            x,r=ratio(*slots(p),12)
            full=''.join(map(str,(x,*r)))
            name=full[:6]
            assert tab['series'].setdefault(name,full)==full
            seen=set()
            for z,row in enumerate(R[:n,i]):
                ab=row[:93].tobytes()+row[324:417].tobytes()
                if (bool(z),ab) in seen:
                    continue
                seen.add((bool(z),ab))
                A,B=inputs(R,p,z)
                old=contact.save(A,B)
                assert old[:6]==name and oldgroups[name].setdefault(ab,old)==old
                label=[old,hits[p,min(z,1)]]
                if label not in classes[name]:
                    classes[name].append(label)
                j=classes[name].index(label)
                assert j<9
                key=name+str(j//3)+str(j%3)
                states[key]=label
                keys=old,four.measure(A,B),contact.measure(A,B),ab
                for d,k in zip(split,keys):
                    d[k].add(key)
                assert lookup.setdefault(keys[1 if mode=='all' else 2],key)==key
        print(mode,len(states),'largest fiber',max(map(len,classes.values())))
        print('multiplicities',[sorted(Counter(map(len,d.values())).items()) for d in split])
        assert all(len(v)==1 for v in split[-1].values())
        tab[mode]=lookup
        tab[mode+'States']=states
    D=directions(oldgroups,True)
    assert len(D)==6201
    support.check(D)
    Path(out).write_text(json.dumps(tab,sort_keys=True,separators=(',',':'))+'\n')


def report(R,low,exact,out):
    counts=Counter()
    for w,v in low.items():
        for z,(r,c) in enumerate(v):
            a=exact[w][z]
            assert [r,c]==a if c else a[0]>=r
            u=contact.decode(contact.save(*inputs(R,w,z)),w[9:])
            if not isinstance(u,str):
                assert a==[int(u[0]*177147),u[1]]
                v[z]=a
                counts[z]+=1
    print('K2',sorted(counts.items()))
    for a in (low,exact):
        print('strings with a miss',len(pending(a)))
        for z in (0,1):
            print(z,sorted(Counter(r if c else -1 for v in a.values() for r,c in [v[z]]).items()))
    for w in ('21111121121122221212111','22221221121122221212111'):
        print(w,four.measure(*inputs(R,w,1)),exact[w][1])
    assemble(R,low,exact,out)


if __name__=='__main__':
    action,rows,strings,*args=sys.argv[1:]
    R=np.fromfile(rows,dtype='uint8').reshape(320,512,648)
    T=Path(strings).read_text().split()
    assert len(set(T))==len(T)==10108
    if action=='report':
        report(R,*[json.loads(Path(p).read_text()) for p in args[:2]],args[2])
    elif action=='first':
        Path(args[1]).write_text(json.dumps(initial(R,T,args[0])))
    else:
        n=int(action)
        exe,data,path=args
        a={} if n==11 else json.loads(Path(path).read_text())
        layer(a,n,exe,data)
        if n==11:
            for w,v in a.items():
                for z,(r,c) in enumerate(v):
                    u=contact.decode(contact.save(*inputs(R,w,z)),w[9:])
                    if not isinstance(u,str):
                        t=int(u[0]*177147)
                        assert (r,c)==(t,u[1]) if c else t>=r
                        v[z]=[t,u[1]]
        Path(path).write_text(json.dumps(a))
        print(*sorted(group(pending(a),n+2)),sep='\n')
