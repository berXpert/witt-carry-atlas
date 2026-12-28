"""Compare raw word counts to the signed graph and enclose limiting masses."""
from pathlib import Path
exec(Path('signed38.py').read_text().split('paths=')[0])
def live(s):
    _,v,(a,b)=s
    return any(v) and a==b!=0

def step(c):
    return Counter((d,j) for (d,i),n in c.items() for j in rows[i] for _ in range(n))

def masses(c):
    return [sum(n for (e,i),n in c.items() if e==d) for d in (1,2,4)]

# Positive transition power and projective states with different incoming P.
paths=[{i} for i in range(48)]
for _ in range(17):paths=[set().union(*(paths[j] for j in r)) for r in rows]
assert all(len(p)==48 for p in paths)
for j in range(24,28):
    assert all(any(j in rows[4*i+a] for a in range(4)) for i in (0,9))
B=[[int(i==j) for j in range(48)] for i in range(48)]
for _ in range(800):
    B=[[sum(B[j][a] for j in r) for a in range(48)] for r in rows]

for l in units:
    front=[s for s,w in low['initial'](seeds,l,10) if live(s)]
    cache={}
    for n in range(3,11):
        front=[t for s in front for pair in low['pairs']
               if live(t:=low['advance'](s,pair,cache))]
        if n<6:continue
        actual=Counter()
        for (X,Y),v,(a,b) in front:
            d=max(i for i,t in enumerate(X) if t)
            assert not any(Y[d:]) and n-d in (1,2,4)
            actual[n-d,states.index((l*Y[0]%3,*split(v),a))]+=1
        if n==6:
            base=c=actual
            print('base',l,sorted(c.items()))
        else:c=step(c)
        assert actual==c
        print(l,n,*masses(c))
    for d in (1,2,4):
        ratios=[(sum(v*B[i][j] for (e,i),v in base.items() if e==d),
                sum(v*B[i][j] for (e,i),v in base.items())) for j in range(48)]
        lo=min(a*10**9//b for a,b in ratios)
        hi=max(-(-a*10**9//b) for a,b in ratios)
        assert 0<lo and hi-lo==1
        print('mass',l,d,lo,hi)
