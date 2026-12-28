"""Reverse paths and positive tests for all nine-unit prefixes."""
from collections import Counter
from itertools import product
import sys
sys.path.insert(0,'../blocks')
from predict import words, flip, quiet, slots, row_back, project

if not __debug__:
    raise RuntimeError('enable assertions')

pairs = tuple(product((1,2),repeat=2))
ends = [f'1{i}211{j}121222' for i,j in pairs]


def back(state,a,b,x):
    z,c,u,v = state
    U,V = row_back(dict(enumerate(u)),dict(enumerate(v)),a,b,z,x)
    gain = min(U.keys()|V.keys())
    assert gain == int(u[0]==0)
    cost = c+1-gain
    if cost>2:
        return None
    assert max(U.keys()|V.keys())-gain <= 1+cost
    def strip(row):
        return tuple(row.get(i+gain,0) for i in range(4))
    return ((z+a)%3,cost,strip(U),strip(V))


def paths(x):
    q = [((s,0,(3-x,s,0,0),(s,x,0,0)),'') for s in (1,2)]
    counts = []
    for n in range(11):
        counts.append(Counter(t for t,w in q))
        if n>=6:
            assert all(t[1]==2 for t,w in q)
            live = [(t[0],w) for t,w in q if not t[2][0]]
            print('sign, length, paths, zero first',x,n,len(q),len(live))
            assert len(live)==16
            if n>=7:
                assert set(live)==set(pattern(n))
            if n<=8:
                yield live
        q = [(t,str(a)+str(b)+w) for s,w in q for a,b in pairs
             if (t:=back(s,a,b,x)) is not None]
    assert counts[8]==counts[10]


def orient(z,w):
    return w if z==1 else flip(w)


def pattern(n):
    for a,b in pairs:
        z=b
        start=str(a)+str(b)
        for i in range(n-7):
            z=3-z
            start+=str(z)*2
        for tail in ends:
            yield (a+b)%3,start+orient(z,tail)


def check_loop(x):
    for b in (1,2):
        for tail in ends:
            z=b
            history=[]
            for w in [orient(b,tail),orient(b,'2211')]:
                for a,d in zip(map(int,w[::2]),map(int,w[1::2])):
                    z=(z-a)%3
                    history.append((a,d,z))
                if len(history)==6:
                    s=(z,0,(3-x,z,0,0),(z,x,0,0))
                    for a,d,_ in reversed(history):
                        s=back(s,a,d,x)
                    assert s[0]==b
                    base=s
                else:
                    for a,d,_ in reversed(history[6:]):
                        s=back(s,a,d,x)
                    assert s==base


def test():
    for x in (1,2):
        check_loop(x)
    by_sign={x:list(paths(x)) for x in (1,2)}
    for n in range(6,9):
        hist=Counter()
        winners=[]
        for w in words(9):
            A,B=slots(w)
            for z,t in by_sign[A[0]][n-6]:
                if z!=B[0] or not quiet(*slots(w+t)):
                    continue
                L=project(w+t)[2]
                k=min(L)
                assert k<=51*3**(n-2)
                hist[k]+=1
                if k==51*3**(n-2):
                    assert L[k]==1
                    assert t[-12:] in (ends[1],flip(ends[1]))
                    winners.append(w+t)
        print('length, histogram',n,sorted(hist.items()))
        print('winners',len(winners),*sorted(winners))
        assert sum(hist.values())==(224 if n==6 else 640)
        assert len(winners)==(14 if n==7 else 12)


if __name__=='__main__':
    test()
