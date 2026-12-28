"""Shared ternary control digits on positive zero-fiber loops."""
import sys
from functools import lru_cache
sys.path[:0]=['../mid37','../mid36']
import lift
from construct import recipe

flip={'H':'K','K':'H'}

def power(n):
    p=1
    while p<n:p*=3
    return p

# An indivisible factor is (direction, degree, trit).
def factors(k,d):
    z=k
    steps=[]
    for t in d[:0:-1]:
        if z=='S':
            z='H'
            steps.append(('K',t,1))
        else:
            z=flip[z]
            steps.append(('S',t,1))
    assert z!='S'
    p,q=((z,d[0],0),),((z,d[0],1),)
    for w in reversed(steps):p,q=q+(w,)+p,p+(w,)+q
    return p,q

@lru_cache(None)
def direct(k,i):
    best=(lift.cost(k,i),())
    for d in lift.groupings(i,False):
        if len(d)==1:continue
        p,q=factors(k,d)
        length=sum(lift.cost(z,t)*power(i//t+1) for z,t,c in p)
        best=min(best,(length,d))
    return best

@lru_cache(None)
def pulse(k,i):
    length,d=direct(k,i)
    if not d:return recipe(k,i,1)
    p,q=factors(k,d)
    # Q P^-1 in matrix order.
    raw=''.join(recipe(z,t,c)*(power(i//t+1)-1) for z,t,c in reversed(p))
    raw+=''.join(recipe(*u) for u in q)
    assert len(raw)==length
    return raw

def setup(k,d):
    # k is the desired direction. The initial rotation changes it once.
    z=k if len(d)%2==0 else flip[k]
    return z, power(3*d[0])

@lru_cache(None)
def shared(k,anchor,height):
    def length(d):
        z,n=setup(k,d)
        v=14*max(n,height)
        a=direct(z,d[0])[0]
        x,y=v+a,v+2*a
        for t in d[1:]:
            w=direct('S',t)[0]
            x,y=x+y+w,x+y+2*w
        return x
    return min((length(g),g) for g in lift.groupings(anchor,False))

def family(k,d,height,h):
    z,n=setup(k,d)
    N=max(n,height)
    assert 0<=h<N and power(N)==N
    V=recipe('S',1,1)
    U=pulse(z,d[0])
    A=V*(N-h)+U+V*h
    B=V*(N-h)+U*2+V*h
    for t in d[1:]:
        W=pulse('S',t)
        A,B=B+W+A,B+W*2+A
    return A

def ranges(m):
    v=1
    while v<m:
        yield v
        v*=3

def groups(m):
    # Greedy finite comparison. A different covering bound is proved in the text.
    a=set(range(2,m+1))
    while a:
        def targets(i):return tuple(i+t for t in ranges(m) if i+t in a)
        group,i=max(((targets(i),i) for i in range(1,m)),key=lambda t:(len(t[0]),-t[0][-1] if t[0] else 0,-t[1]))
        a.difference_update(group)
        yield i,group

def schedule(m,force=False):
    yield 0,(1,)
    for i,g in groups(m):
        h=3*(g[-1]-i)
        cost=sum(shared(k,i,h)[0] for k in 'HK')
        naive=sum(lift.plan(k,t)[0] for k in 'HK' for t in g)
        if force or cost<naive:
            yield i,g
        else:
            for t in g:yield 0,(t,)

def build(m,trits,force=False):
    raw=[]
    for i,g in schedule(m,force):
        for k in 'HK':
            if i==0:
                raw.append(lift.block(k,g[0],trits.get((k,g[0]),0)))
            else:
                height=3*(g[-1]-i)
                length,d=shared(k,i,height)
                n=sum(trits.get((k,t),0)*(t-i) for t in g)
                u=family(k,d,height,n)
                assert len(u)==length
                raw.append(u)
    return ''.join(raw)

def total(m,force=False):
    s=41
    count=0
    for i,g in schedule(m,force):
        if i:
            count+=1
            s+=sum(shared(k,i,3*(g[-1]-i))[0] for k in 'HK')
        else:s+=sum(lift.plan(k,g[0])[0] for k in 'HK')
    return s,count

if __name__=='__main__':
    for m in (3,4,8,12,24,42,81,243,729):
        print('pairs',m,lift.total(m),*total(m),*total(m,True))
    print('width twelve',list(schedule(12,True)))
    print('direct improvements',[(k,i) for i in range(1,43) for k in 'HKS' if direct(k,i)[1]][:10])
