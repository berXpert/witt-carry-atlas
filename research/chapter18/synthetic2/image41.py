"""Compare predicted ratio supports to actual diagonal words at ten pairs."""
from pathlib import Path
exec(Path('law41.py').read_text().split('for l in units:')[0])

def quotient(y,x):
    out=[]
    assert x[0]
    for i,t in enumerate(y):
        out.append((t-sum(x[i-j]*v for j,v in enumerate(out)))*x[0]%3)
    return tuple(out)

def propagate(front):
    dest=set()
    for d,i,r in front:
        z=states[i][0]
        for j in rows[i]:
            w=states[j][0]
            p=(z-w)%3
            e=int(bool(w))
            y=(0,p)+r[1:]
            x=(p*(1+e)%3,1+e*r[1])+tuple(e*t for t in r[2:])+(0,)
            dest.add((d,j,quotient(y,x)))
    return dest

def slot(s):
    (X,Y),v,(a,b)=s
    d=max(i for i,t in enumerate(X) if t)
    return d,states.index((l*Y[0]%3,*split(v),a))

for l in units:
    words=[s for s,w in low['initial'](seeds,l,10) if live(s)]
    cache={}
    for n in range(3,11):
        words=[t for s in words for pair in low['pairs']
               if live(t:=low['advance'](s,pair,cache))]
        if n==7:
            front=set()
            for s in words:
                d,i=slot(s)
                front.add((7-d,i,(0,1 if not states[i][0] else 2)))
        if n<8:continue
        front=propagate(front)
        actual=set()
        for s in words:
            d,i=slot(s)
            (X,Y),_,_=s
            actual.add((n-d,i,quotient(Y[d:d-(n-5):-1],X[d:d-(n-5):-1])))
        assert actual==front
        print(l,n,n-7,len(words),len(front))
front={(0,i,(0,1 if not t[0] else 2)) for i,t in enumerate(states)}
for j in range(1,13):
    front=propagate(front)
    count=Counter(i for _,i,r in front)
    assert len(count)==48 and max(count.values())<=2**j
    print('universal',j,len(front),min(count.values()),max(count.values()))
