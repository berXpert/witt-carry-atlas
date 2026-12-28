"""Positive ratio rotations, in application order."""
import sys
sys.path.insert(0,'k4')
from future import update
from itertools import product
from functools import lru_cache

if not __debug__:
    raise RuntimeError('enable assertions')


def power(n):
    p=1
    while p<=n:
        p*=3
    return p


def units(n):
    terms=[]
    j=1
    while n:
        terms.extend([j]*(n%3))
        n//=3
        j*=3
    return terms


@lru_cache(None)
def pulse(t,D):
    u=units(t)
    if len(u)==1:
        assert D in ('K','S')
        return D*t
    k=min(range(1,len(u),2),key=lambda i:abs(2*i-len(u)))
    i=sum(u[:k])
    j=t-i
    a,b={'H':('K','S'),'K':('S','H'),'S':('K','H')}[D]
    A,B=pulse(i,a),pulse(j,b)
    return A+B+A*(power(t//i)-1)+B*(power(t//j)-1)


def chunks(i):
    s=''
    while i:
        s=str(i%3)+s
        i//=3
    h=0
    while h<len(s):
        end=min(len(s),h+2**(h//2))
        t=int(s[h:end],3)*3**(len(s)-end)
        h=end
        if t:
            if t%2:
                yield t
            else:
                j=units(t)[0]
                yield t-j
                yield j


def rotate(m,i,h):
    k,*tail=chunks(i)
    N=power(3*i-1)
    assert 0<=h<N
    U=pulse(k,'K')
    A='S'*h+U+'S'*(N-h)
    B='S'*h+U*2+'S'*(N-h)
    for t in tail:
        W=pulse(t,'S')
        A,B=A+W+B,A+W*2+B
    return A+'S'*(-len(A)%power(m))


def step(r,b,letter):
    # Choose q so that -F-bqE gives minus the designated matrix.
    return update(update(r,3-b,1),b,b if letter=='S' else 3-b)


def test(m):
    points=list(product(range(3),repeat=m+1))
    for b in (1,2):
        moves={k:{r:step(r,b,k) for r in points} for k in 'KS'}
        for i in range(1,m):
            results=[]
            n=power(min(m-i,i))
            for h in range(n):
                w=rotate(m,i,h)
                v=[]
                for r in points:
                    if r[0] not in (0,b):
                        continue
                    y=r
                    for k in w:
                        y=moves[k][y]
                    if r[0]==0:
                        assert y==r
                    else:
                        v.append(y)
                for j,prev in enumerate(results):
                    d=i+units(h-j)[0]
                    assert all(a[:d]==c[:d] and a[d]!=c[d] for a,c in zip(v,prev))
                results.append(v)
    print('width',m,'all digit differences and held fibers pass')


if __name__=='__main__':
    for i in range(1,10001):
        c=list(chunks(i))
        assert sum(c)==i and all(d%2 for d in c)
        assert all(3*d>sum(c[j:]) for j,d in enumerate(c))
        assert c==sorted(c,reverse=True)
    for m in range(2,7):
        test(m)
