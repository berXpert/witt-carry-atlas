"""Run both finite reductions. Write the 19-unit silent answers."""
from collections import Counter
from pathlib import Path
import sys
import subprocess
import numpy as np
sys.path.insert(0,'k5')
from data import words,slots,quiet
import json

if not __debug__:
    raise RuntimeError('enable assertions')


def check(exe,tests):
    values=subprocess.check_output([exe],input=b''.join(a+b' '+b.encode()+b'\n' for a,b in tests))
    ans=[list(map(int,s.split())) for s in values.splitlines()]
    assert len(ans)==len(tests)
    return ans


def shallow(path,exe,out):
    R=np.fromfile(path,dtype='uint8').reshape(320,512,648)
    T=[w for w in words(19) if quiet(*slots(w))]
    assert len(T)==928
    trits=bytes.maketrans(bytes(range(3)),b'012')
    groups={}
    for w in T:
        groups.setdefault(w[:9],[]).append(w)
    answers={}
    total=0
    for p,G in groups.items():
        i=int(p.translate(str.maketrans('12','01')),2)
        rows=[r.tobytes().translate(trits) for r in R[:,i]]
        unique=list(dict.fromkeys(rows))
        tests=[(a,w[9:]) for a in unique for w in G]
        total+=len(tests)
        value=dict(zip(tests,check(exe,tests)))
        for w in G:
            v=[value[a,w[9:]] for a in rows]
            assert all(x==v[1] for x in v[2:]),(w,v)
            answers[w]=v[:2]
    print('silent',len(T),'cases',320*len(T),'distinct',total)
    Path(out).write_text(json.dumps(answers,sort_keys=True,indent=1)+'\n')


def prefixes(answers):
    return sorted({w[:11] for w,v in answers.items() if [729,0] in v})


def deep(path,exe,data,out):
    answers=json.loads(Path(path).read_text())
    P=prefixes(answers)
    total=0
    with open(data,'rb') as f:
        rows={p:[] for p in P}
        for z in range(968):
            for p in P:
                w,a,b=f.readline().split()
                assert w.decode()==p and len(a)==len(b)==972
                rows[p].append(a+b)
        assert not f.read()
    for w,v in answers.items():
        if [729,0] not in v:
            continue
        tests=[(a,w[11:]) for a in rows[w[:11]]]
        unique=list(dict.fromkeys(tests))
        total+=len(unique)
        vals=dict(zip(unique,check(exe,unique)))
        u=[vals[t] for t in tests]
        assert all(x==u[1] for x in u[2:]) and all(x[1] for x in u)
        for x,y in zip(v,u):
            assert x==([729,0] if y[0]>=729 else y)
        answers[w]=u[:2]
    print('deep prefixes',len(P),'distinct',total)
    for i in range(2):
        print(i,sorted(Counter(v[i][0] for v in answers.values()).items()))
    Path(out).write_text(json.dumps(answers,sort_keys=True)+'\n')


if __name__=='__main__':
    action,*args=sys.argv[1:]
    if action=='prefixes':
        print(*prefixes(json.loads(Path(args[0]).read_text())),sep='\n')
    else:
        {'deep':deep,'shallow':shallow}[action](*args)
