"""Joint survival with actual vectors. Run from synthetic2."""
from collections import Counter
from itertools import product
from runpy import run_path

low=run_path('../mid36/low.py')
seeds=low['seeds']()
lines=[(1,0),(0,1),(1,1),(2,1)]
units=(1,2)
states=list(product(range(3),lines,units,units))

def scale(v,a):
    return tuple(x*a%3 for x in v)

def split(v):
    s=v[1] or v[0]
    return scale(v,s),s

def edges(z,v,a,b):
    x,y=scale(v,a)
    for p,q in product(units,repeat=2):
        w=(z-p)%3
        t=(y+p*x)%3
        u=((1+p)*x+q*w*t)%3
        c=b*p*(1+q*w)%3
        if (u or t) and c:
            yield states.index((w,*split((u,t)),c))

rows=[list(edges(*s)) for s in states]
paths=[{i} for i in range(48)]
for k in range(1,101):
    paths=[set().union(*(paths[j] for j in row)) for row in rows]
    if min(map(len,paths))==48:break
print('exponent',k,min(map(len,paths)))
assert k==17 and min(map(len,paths))==48

# Exact continuation counts to each projective terminal state.
B=[[int(i//4==j) for j in range(12)] for i in range(48)]
for _ in range(200):
    B=[[sum(B[j][h] for j in row) for h in range(12)] for row in rows]
assert all(B[i]==B[i//4*4] for i in range(48))

for l in units:
    words=[s for s,w in low['initial'](seeds,l,2)]
    cache={}
    for n in range(2,8):
        actual=Counter()
        for (X,Y),v,u in words:
            if any(v) and any(u):
                line,b=split(u)
                actual[line,states.index((l*Y[0]%3,*split(v),b))]+=1
        if n==2:
            counts=actual
            masses=[]
            for d in lines:
                print('seed',l,d,sorted((i,c) for (e,i),c in counts.items() if d==e))
                masses.append([sum(c*B[i][h] for (e,i),c in counts.items() if d==e)
                               for h in range(12)])
            total=list(map(sum,zip(*masses)))
            for d,m in zip(lines,masses):
                lo=min(a*10**9//b for a,b in zip(m,total))
                hi=max(-(-a*10**9//b) for a,b in zip(m,total))
                assert hi-lo<=1
                print('mass',l,d,lo,hi)
        assert actual==counts
        print(n,*(sum(c for (e,i),c in actual.items() if e==d) for d in lines))
        if n==7:break
        counts2=Counter()
        for (d,i),c in counts.items():
            for j in rows[i]:counts2[d,j]+=c
        counts=counts2
        words=[low['advance'](s,p,cache) for s in words for p in low['pairs']]
