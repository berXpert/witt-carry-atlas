"""Classify the 7/3 prefixes and trace returns to the last vanishing principal part."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, 'research/chapter16/census13')
from check import load, word


def data(row):
    m,h,p,q = row
    j = max(p,q) if h == 2*m else h
    tau = (1 if p>q else 2) if h == 2*m else 0
    return m,j,tau


def active(row):
    m,j,tau = data(row)
    return row[1] >= 2*m and 3*j >= 7*m


def vec(x,y,s,t):
    return tuple((a*s+b*t)%3 for a,b in zip(x,y,strict=True))


def step(x,y,t,a,b):
    c = (t-a)%3
    q = vec(x,y,a-b*c*c,b*c)
    return vec((0,)+x,q+(0,),1,1),vec((0,)+y,q+(0,),1,c),c


def alternating(a,n):
    return [(a,3-a)]+[(b,b) for k in range(n-2) for b in [a if k%2==0 else 3-a]]+[
        (a,3-a) if n%2==0 else (3-a,a)]


def returns():
    for tau in [0,1,2]:
        states = [((1,),(0,),tau,[])]
        for n in range(1,8):
            new = []
            hits = []
            for x,y,t,w in states:
                for a,b in product((1,2),repeat=2):
                    X,Y,c = step(x,y,t,a,b)
                    if not any(Y):
                        hits.append(w+[(a,b)])
                    else:
                        new.append((X,Y,c,w+[(a,b)]))
            if 2<=n<=5:
                assert hits == ([] if tau else [alternating(a,n) for a in (1,2)])
            print('first returns',tau,n,len(hits),'example', ''.join(str(a)+str(b) for a,b in hits[0]) if hits else '-')
            states = new


def trace(A,n):
    roots = set()
    small = set()
    starts = set()
    summary = Counter()
    hist = Counter()
    for i,row in enumerate(A[n]):
        if not i%3 or not i//3%3 or not active(row):
            continue
        m,j,tau = data(row)
        if 3*j != 7*m:
            continue
        v,t = i,n
        path = []
        while v//3%3 and v//9%3:
            path.append((v//3%3,v%3))
            v,t = v//9,t-2
            assert active(A[t][v])
        roots.add((t,v))
        r,d,s = data(A[t][v])
        if 2*d < 5*r:
            small.add((t,v))
            summary['rank two'] += 1
            continue
        summary['rank one'] += 1
        x,y = (1,),(0,)
        u,k = v,t
        for a,b in reversed(path):
            if not any(y):
                start = k,u,s
            x,y,s = step(x,y,s,a,b)
            u,k = 9*u+3*a+b,k+2
            l,e,tr = data(A[k][u])
            assert s==tr and l==3*r and (not any(y))==(2*e>=5*l)
            r = l
        assert (k,u,s)==(n,i,tau) and any(y)
        for a in (1,2):
            if a==s:
                continue
            b = 3-a
            summary['rank one signs'] += 1
            _,Y,c = step(x,y,s,a,b)
            if any(Y):
                continue
            summary['return'] += 1
            t,v,initial = start
            length = (n+2-t)//2
            pairs = list(reversed(path[:length-1]))+[(a,b)]
            first = pairs[0][0]
            starts.add((t,v,first))
            if initial==0 and pairs==alternating(first,length):
                assert v//3%3
                M = A[t][v][0]
                l,e,tr = data(A[t+2][9*v+4*first])
                assert l==3*M and tr==3-first and e<9*M
                assert e<8*M or v//9%3
                hist['alternating',length,'short' if e<8*M else 'long'] += 1
            else:
                hist['other',length,initial] += 1
    print(n,'entries',len(roots),'nonzero',len(small),'last starts with sign',len(starts))
    print(sorted(summary.items()))
    print(sorted(hist.items()))
    return small


def jobs(A,small,binary):
    groups = defaultdict(list)
    for n,i in small:
        m,j,tau = data(A[n][i])
        p = 5*m-2*j
        while p<m:
            p *= 3
        if p==m:
            groups[n,64*((5*m+127)//128)].append(i)
    print('need direct jets',sum(map(len,groups.values())))
    for (n,cap),indices in sorted(groups.items()):
        indices.sort()
        data_in = f'{n} {cap} {len(indices)}\n'+' '.join(map(str,indices))+'\n'
        out = subprocess.check_output([binary],input=data_in,text=True)
        for i,line in zip(indices,out.splitlines(),strict=True):
            index,m,h,a,b = line.split()
            assert int(index)==i and (int(m),int(h))==A[n][i][:2]
            assert int(m)+len(a)==int(h)+len(b)==cap
            yield line


if __name__=='__main__':
    if not __debug__ or len(sys.argv)!=4:
        raise SystemExit('Supply atlas directory, jets and output path with assertions enabled')
    returns()
    A = load(Path(sys.argv[1]),13)
    small = trace(A,12) | trace(A,13)
    with open(sys.argv[3],'w') as out:
        for line in jobs(A,small,sys.argv[2]):
            print(line,file=out)
