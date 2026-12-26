from itertools import product
from collections import Counter
from pathlib import Path
import sys
def windows(w,t):
 def lim(j):return (9,21,27)[j%3]*9**(j//3)
 def L(j,x):return 3**(j+1) if x=='0' else lim(j)
 return tuple(min([min(lim(len(w)+j),3**(len(w)+j+1))]+[t[w[:i]][0]*L(j+len(w)-1-i,x) for i,x in enumerate(w)]) for j in range(3))

def predict(s,d,m):
    if s=='0201':return 8*d,12*d+m
    if s.startswith('100'):
        return (4*m,5*m) if m<3*d else (12*d,6*d+3*m)
    if s.startswith('10'):return 18*d,9*d+3*m
    if s.startswith('1'):return 18*d,15*d+3*m
    if s=='0122':return 12*d,14*d+m
    if s=='2201':return 12*d,17*d+m
    if s=='2211':return 18*d,20*d+m
    raise ValueError(s)


def requests(t):
    for w,(d,e,p,q) in list(t.items())[1:]:
        if p==q:continue
        m=max(p,q)
        x,y,z=windows(w,t)
        assert x>3*d and y>=9*d and z>=12*d
        if not 5*d<2*m<8*d:continue
        kind='low' if m<3*d else 'high' if m>3*d else 'equal'
        if kind=='high':
            v=w[:-2]
            D=t[v][0]
            X,Y,Z=windows(v,t)
            assert w[-2]=='0' and t[v][1]>=2*D and d==2*D
            assert X>3*D and Y>=8*D and Z>=12*D
        ss='1001 1002 0122 0201 2201 2211 1111 1122 1211 1222' if m<3*d else '1001 1002 0201 1011 1012 1021 1022'
        for s in ss.split():
            path=w+(s.translate(str.maketrans('12','21')) if p<q else s)
            group='double-zero' if s.startswith('100') else 'zero-units' if s.startswith('10') else 'units' if s.startswith('1') else s
            yield path,kind,group,predict(s,d,m), x>=6*d and z>=18*d


def main(folder):
    t={'':(1,)}
    for n in range(1,10):
        with (folder/f'atlas{n}').open() as f:
            for ds,l in zip(product('012',repeat=n),f,strict=True):
                t[''.join(ds)]=tuple(map(int,l.split()))
    jobs=list(requests(t))
    for n in range(10,14):
        want={int(w,3):w for w,*_ in jobs if len(w)==n}
        with (folder/f'atlas{n}').open() as f:
            for i,l in enumerate(f):
                if i in want:t[want[i]]=tuple(map(int,l.split()))
    count=Counter()
    first={}
    for path,kind,group,pred,strong in jobs:
        obs=tuple(sorted(t[path][2:]))
        k=kind,group,strong
        if kind=='high' or strong or (group=='double-zero' and kind=='low'):
            assert pred==obs
        count[k,pred==obs]+=1
        if pred!=obs:first.setdefault(k,(path,pred,obs))
    for k in sorted(set(k for k,b in count)):
        print(*k,count[k,True],count[k,False],first.get(k,'-'))
if __name__=='__main__':main(Path(sys.argv[1]))
