"""Read normalized recent first digits using the high sparse slots."""
from runpy import run_path
from itertools import product
from collections import Counter
low=run_path('../mid36/low.py')
seeds=low['seeds']()
pairs=low['pairs']

def read(z,X,Y,length):
    # Represent the reverse numerator and denominator of Y/X.
    x,y=list(X),list(Y)
    out=[]
    for _ in range(length):
        r=y[1]*x[0]%3
        c=(y[2]-r*x[1])*x[0]%3
        assert y[0]==0 and r==(1 if z==0 else 2)
        p=c if c else -z%3
        assert p in (1,2)
        out.append(p)
        e=int(bool(z))
        a=[(u-e*v)%3 for u,v in zip(x,y[1:])]
        b=[(v+p*(1+e)*w-p*u)%3 for u,v,w in zip(x,y,y[1:])]
        assert a[0] and b[0]==0
        x,y,z=a,b,(z+p)%3
    return out

for l in (1,2):
    front=[(s,w) for s,w in low['initial'](seeds,l,7)]
    cache={}
    for n in range(2,8):
        heads=Counter()
        for ((X,Y),v,(a,b)),w in front:
            heads[X[n]==l*(b-a)%3]+=1
            assert X[n]==l*(b-a)%3 and not Y[n]
            if not (any(v) and (a or b)):continue
            heads['joint']+=1
            z=l*Y[0]%3
            if n>=3:
                assert Y[n-1]==X[n]*(1 if z==0 else 2)%3
            if n>=4 and X[n]:
                P=w[-1][0]*l%3
                prev=(z+P)%3
                (U,V),_=low['old']['from_seed'](l,7,w[:-1])
                assert (X[n-1]*X[n]-U[n-2]*U[n-1])%3==(P if not prev*z else 0)

                for r in range(1,n-2):
                    assert read(z,X[n:n-r-2:-1],Y[n:n-r-2:-1],r)==[p*l%3 for p,q in w[-r:][::-1]]
                heads['read']+=1
        print(l,n,heads[True],heads[False],heads['joint'],heads['read'])
        if n<7:front=[(low['advance'](s,p,cache),w+(p,)) for s,w in front for p in pairs]

# Add the normalized next coefficient to the signed chain.
lib={}
exec(open('signed38.py').read().split('paths=')[0],lib)
rows=lib['rows']
states=lib['states']
links=[]
for i,row in enumerate(rows):
    for r in range(3):
        edges=[]
        for j in row:
            z,w=states[i][0],states[j][0]
            edges.append(3*j+(r+(z-w if not z*w else 0))%3)
        links.append(edges)
paths=[{i} for i in range(144)]
for k in range(1,101):
    paths=[set().union(*(paths[j] for j in row)) for row in links]
    if min(map(len,paths))==144:break
print('lift',k,min(map(len,paths)))
assert k==29 and min(map(len,paths))==144
