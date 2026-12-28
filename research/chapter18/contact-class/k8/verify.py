"""Three nested precision tests for the complete 21-unit sample."""
from pathlib import Path
from collections import Counter
import json
import subprocess
import sys
sys.path[:0]=['k5','k7']
import numpy as np
from data import words,slots,quiet
from future import advance
from decoder import save,decode

if not __debug__:
    raise RuntimeError('enable assertions')


def silent(p,A,B):
    if len(p)==21:
        if quiet(A,B):
            yield p
        return
    for t in ('11','12','21','22'):
        yield from silent(p+t,*advance(A,B,*map(int,t)))


def group(strings,n):
    g={}
    for w in strings:
        g.setdefault(w[:n],[]).append(w)
    return g


def run(exe,rows,strings,n):
    unique=list(dict.fromkeys(rows))
    data=b''.join(a+b' '+w[n:].encode()+b'\n' for a in unique for w in strings)
    ans=subprocess.check_output([exe],input=data).splitlines()
    assert len(ans)==len(unique)*len(strings)
    index={a:i*len(strings) for i,a in enumerate(unique)}
    result={}
    for j,w in enumerate(strings):
        v=[ans[index[a]+j] for a in rows]
        assert all(x==v[1] for x in v[2:]),(w,v[:10])
        result[w]=[list(map(int,x.split())) for x in v[:2]]
    return result


def shallow(exe,path,out):
    R=np.fromfile(path,dtype='uint8').reshape(320,512,648)
    T=[w for p in '12' for w in silent(p,*slots(p))]
    assert len(T)==3028
    answers={}
    trits=bytes.maketrans(bytes(range(3)),b'012')
    for p,g in group(T,9).items():
        i=int(p.translate(str.maketrans('12','01')),2)
        v=[a.tobytes().translate(trits) for a in R[:,i]]
        answers.update(run(exe,v,g,9))
    Path(out).write_text(json.dumps(answers,sort_keys=True)+'\n')
    print('first pass',len(answers),len(answers)*320)


def pending(a):
    return [w for w,v in a.items() if any(not c for r,c in v)]


def read(path,keys,n,width):
    rows={p:[] for p in sorted(keys)}
    with open(path,'rb') as f:
        for z in range(n):
            for p in rows:
                w,*data=f.readline().split()
                a=b''.join(data)
                assert w.decode()==p and len(a)==width
                rows[p].append(a)
        assert not f.read()
    return rows


def refine(old,new):
    for w,v in new.items():
        for (r,c),(t,u) in zip(old[w],v):
            assert (r,c)==(t,u) if c else t>=r
        old[w]=v


def second(exe,first,data,path,out):
    a=json.loads(Path(first).read_text())
    G=group(pending(a),11)
    rows=read(data,G,968,1944)
    for p,g in G.items():
        refine(a,run(exe,rows[p],g,11))
    R=np.fromfile(path,dtype='uint8').reshape(320,512,648)
    counts=Counter()
    for w,v in a.items():
        i=int(w[:9].translate(str.maketrans('12','01')),2)
        for z in (0,1):
            row=R[z,i]
            key=save(bytes(162)+row[:93].tobytes(),bytes(324)+row[324:417].tobytes())
            value=decode(key,w[9:])
            if not isinstance(value,str):
                counts[z]+=1
                r,c=v[z]
                t,u=int(value[0]*59049),value[1]
                assert (r,c)==(t,u) if c else t>=r
                v[z]=[t,u]
    print('second pass',sum(map(len,G.values())),len(G),'K2',sorted(counts.items()))
    print('remaining',len(pending(a)))
    Path(out).write_text(json.dumps(a,sort_keys=True)+'\n')



def final(exe,first,second,data,high,out):
    a=json.loads(Path(second).read_text())
    G=group(pending(a),13)
    keys=group(pending(json.loads(Path(first).read_text())),11)
    base=read(data,keys,968,1944)
    top=read(high,G,1468,1486)
    assert len(top)==6
    for p,g in G.items():
        rows=[base[p[:11]][min(i,967)]+u for i,u in enumerate(top[p])]
        refine(a,run(exe,rows,g,11))
    assert not pending(a)
    for z in (0,1):
        print(z,sorted(Counter(v[z][0] for v in a.values()).items()))
    Path(out).write_text(json.dumps(a,sort_keys=True)+'\n')


if __name__=='__main__':
    action,*args=sys.argv[1:]
    if action=='prefixes':
        print(*sorted(group(pending(json.loads(Path(args[0]).read_text())),int(args[1]))),sep='\n')
    else:
        {'shallow':shallow,'second':second,'final':final}[action](*args)
