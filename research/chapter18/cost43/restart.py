"""Row 21 restart. Only the frozen words and an integer-ghost stream are inputs."""
import sys
from pathlib import Path
from collections import Counter

def advance(x,y,p,w):
    # p already normalized by the first sign, w is the second multiplier.
    return ([ (p*(1+w)*u+w*v+old)%3 for u,v,old in zip(x,y,[0]+x)],
            [0]+[(v+p*u)%3 for u,v in zip(x[:-1],y)])

def transfer(pairs,side):
    x,y=[1-side]+[0]*16,[side]+[0]*16
    for p,w in pairs:x,y=advance(x,y,p,w)
    return [(2*x[i]+y[i]+sum(c*y[i-j] for j,c in [(1,2),(3,1),(5,1)] if i>=j))%3 for i in range(17)]

def check(line,A,B):
    word,s,K,*_=line.split()
    u=[int(s)*int(v)%3 for v in word]
    assert u[0]==1 and s=='2' and len(u)==43
    lim={531441:1595052,1594323:4782969}[int(K)]
    z=B[236196]*2%3
    pairs=[]
    for a,b in zip(u[21::2],u[22::2]):
        z=(z-a)%3
        pairs.append((2*a%3,b*z%3))
    assert z==0
    out=Counter()
    lower=[]
    for i in range(12):
        orders=[]
        for side in range(2):
            poly=transfer(pairs[i:],side)
            orders.append(next((j for j,m in enumerate(poly) if m),99))
            for j,c in enumerate(poly):
                if not c:continue
                scale=3**j
                if not i:
                    start=(3+side*2)*59049
                    assert lim//scale<=19683
                    for r in range(lim//scale+1):
                        out[r*scale]+=c*(A,B)[side][start+r]
                else:
                    cutoff=3**(8+i+side+j)
                    if cutoff>lim:continue
                    assert (i,side,cutoff)==(1,0,lim)
                    a,b=u[21:23]
                    v=(2*B[236196]-a)%3
                    x,y=2*A[157464],2*B[275562]
                    t=y+2*a*x
                    out[lim]-=2*c*b*(t*t+v*a*x*x)
        lower.append((8+i+min(orders),8+i+min(orders[0],orders[1]+1)))
    for (j,_),(k,h) in zip(lower,lower[1:]):
        assert j<=k<=j+1 and h>=j+1
    first=min(j for j,c in out.items() if c%3)
    assert first==lim and out[first]%3==(2 if lim==1595052 else 1)
    return first,out[first]%3,tuple(j for j,h in lower[:4])

words=Path('../cost41/pending.txt').read_text().splitlines()
assert len(set(words))==len(words)==64 and 314929*3**48<2**128 and 26*3**24<2**64
with open(sys.argv[1]) as f:
    for key in sorted(set(w[:21] for w in words)):
        A,B=(bytes(map(int,c)) for c in next(f).split())
        assert len(A)==len(B)==314929
        assert not any(A[:118098]) and A[118098]==1 and not any(B[:236196])
        hist=Counter(check(w,A,B) for w in words if w.startswith(key))
        print(key,sorted(hist.items()),flush=True)
    assert not f.read()
