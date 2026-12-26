"""Collision descendants and complete extrema through length ten."""
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys
from runpy import run_path

root=Path(__file__).resolve().parents[1]
build=run_path(str(root/'truncate/check.py'))['build']


def diff(x,y):
    return next(i for i in range(2,min(len(x),len(y))) if x[i]!=y[i])


def window(w,j,depth):
    a=[min((9,21,27)[(j+len(w))%3]*9**((j+len(w))//3),3**(j+len(w)+1))]
    for i in range(len(w)):
        k=j+len(w)-1-i
        a.append((9,21,27)[k%3]*9**(k//3)*depth[w[:i]])
    return min(a)


def check(path):
    depth={'':1}
    cases={}
    for n in range(1,11):
        names=[''.join(t) for t in product('012',repeat=n)]
        if len(sys.argv)>2:
            raw=(Path(sys.argv[2])/f'jet{n}').read_bytes()
        else:
            raw=subprocess.check_output([str(path/'gen'),str(n)])
        rows=dict(zip(names,raw.splitlines(),strict=True))
        with open(Path(sys.argv[1])/f'atlas{n}') as f:
            for w,line in zip(names,f,strict=True):
                d,e,p,q=map(int,line.split())
                depth[w]=d
                m=max(p,q)
                if n not in (5,7) or '0' in w or e!=2*d or not 2*d<m<3*d:
                    continue
                assert all(window(w,j,depth)>=k*d for j,k in enumerate((6,9,18)))
                c='1' if p>q else '2'
                for tail,L in [('',2*m),('1',2*m+3*d),('2',2*m+3*d)]+[
                        (a+a,6*m) for a in '12']:
                    x,y=(w+c+t+tail for t in '12')
                    cases.setdefault(len(x),{})[(x,y)]=L
        if n<7:
            continue
        trials=cases[n]
        for (x,y),v in trials.items():
            assert diff(rows[x],rows[y])==v,(x,y,v)
        order=sorted(names,key=lambda w:rows[w][2:])
        D=max(diff(rows[x],rows[y]) for x,y in zip(order,order[1:]))
        groups={}
        for x in order:
            groups.setdefault(rows[x][2:D],[]).append(x)
        deepest={tuple(sorted((x,y))) for group in groups.values()
                 for i,x in enumerate(group) for y in group[:i]}
        assert all('0' not in x+y for x,y in deepest)
        if n>=9:
            assert deepest=={pair for pair,v in trials.items() if v==D}
        print(n,len(trials),max(trials.values()),D,len(deepest))
        if n>=9:
            print(*sorted(deepest))


if __name__=='__main__':
    with TemporaryDirectory() as tmp:
        if len(sys.argv)==2:
            build(root/'ancestry/scan.cpp',Path(tmp))
        check(Path(tmp))
