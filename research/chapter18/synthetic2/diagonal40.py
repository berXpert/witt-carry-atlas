"""Diagonal entrances, exact degree deficits and reversed suffixes."""
from pathlib import Path
exec(Path('reverse39.py').read_text().split('for l in (1,2):')[0])

def alive(s):
    _,v,(a,b)=s
    return any(v) and a==b!=0

for l in (1,2):
    front=[(s,w,None) for s,w in low['initial'](seeds,l,10) if alive(s)]
    cache={}
    for n in range(2,11):
        counts=Counter()
        new=[]
        for s,w,start in front:
            (X,Y),v,u=s
            d=max(i for i,x in enumerate(X) if x)
            z=l*Y[0]%3
            if start is None:
                label=''.join(str(l*t%3) for t in (Y[0],X[1],Y[1],*v))
                if not any(Y[d:]) and d:
                    start=n-d
                    label='D'+str(start)
                counts[label]+=1
            else:
                assert d==n-start and not any(Y[d:])
                counts['old'+str(start)]+=1
            if n<=7:
                for r in range(1,d-2):
                    assert read(z,X[d:d-r-2:-1],Y[d:d-r-2:-1],r)==[p*l%3 for p,q in w[-r:][::-1]]
                    counts['tests']+=1
            if n<10:
                for p in pairs:
                    t=low['advance'](s,p,cache)
                    if alive(t):new.append((t,w+(p,),start))
        print(l,n,sorted(counts.items()))
        front=new
