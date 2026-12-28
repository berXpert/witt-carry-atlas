"""First row of each map is encoded by the least significant trits."""
from domain import data, tables, degrees
from itertools import combinations
from subprocess import run, check_output
from tempfile import TemporaryDirectory
from pathlib import Path

LABEL = (111,81,27,2,10,0,9,3,0,1)
HIT = (7,27,9,3,5,3,3,0,1,0)


def read(x, columns):
    assert len(x)==len(columns)==10
    size = 1
    while max(columns)>=3**size:
        size += 1
    return tuple(sum(a*(b//3**i%3) for a,b in zip(x,columns))%3
                 for i in range(size))


def build():
    labels, observations = data(), tables()
    full, partial = {}, {}
    for i,(x,t) in enumerate(zip(labels,observations)):
        k = read(x,LABEL)
        word = ''.join(str(1+int(c)) for c in format(i%32,'05b'))
        assert k not in full
        full[k] = (word,i>=32,t)
        k = read(x,HIT)
        for suffix,v in t.items():
            old = partial.setdefault((k,suffix),v)
            assert old==v
    return full,partial


def conflicts(labels,observations,mode):
    result = set()
    for i,j in combinations(range(64),2):
        a,b = observations[i],observations[j]
        if mode=='promise' and all(a[k]==b[k] for k in a.keys()&b.keys()):
            continue
        if mode=='table' and a==b:
            continue
        d = [(u-v)%3 for u,v in zip(labels[i],labels[j])]
        c = next(t for t in d if t)
        result.add(''.join(str(v*c%3) for v in d))
    return sorted(result)


if __name__=='__main__':
    labels,obs = data(),tables()
    full,partial = build()
    print('labels, tables, eligibility domains, partial keys',len(full),
          len(set(tuple(sorted(t.items())) for t in obs)),
          len(set(tuple(sorted(t)) for t in obs)),len(partial))
    print('degrees',*degrees)
    for cols in (LABEL,HIT):
        for row in zip(*(read(x,cols) for x in
                         [[int(i==j) for i in range(10)] for j in range(10)])):
            print(*row)
    with TemporaryDirectory() as tmp:
        exe = str(Path(tmp)/'solve')
        run(['c++','-std=c++17','-O3','search.cpp','-o',exe],check=True)
        for mode,r in [('promise',3),('table',4)]:
            D = conflicts(labels,obs,mode)
            for n in (r,r+1):
                out = check_output([exe],input=str(n)+'\n'+'\n'.join(D),text=True)
                answer = out.split('nodes')[0].split()
                if n==r:
                    assert answer==['none']
                else:
                    cols = list(map(int,answer))
                    assert len(cols)==10 and all(0<=u<3**n for u in cols)
                    for w in D:
                        assert any(sum(int(a)*(b//3**i%3) for a,b in zip(w,cols))%3
                                   for i in range(n))
                print(mode,len(D),n,out.strip())
