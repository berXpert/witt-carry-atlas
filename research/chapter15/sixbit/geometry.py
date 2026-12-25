"""Exact line costs on binary words, with an augmented vector at one site."""
from pathlib import Path
from math import prod,log2
from collections import Counter

def rank(rows):
    pivots={}
    for x in rows:
        while x:
            k=x.bit_length()
            if k not in pivots:
                pivots[k]=x
                break
            x^=pivots[k]
    return len(pivots)

def profile(degrees):
    x=[1+sum((int(row[d])<<(i+1)) for i,d in enumerate(degrees)) for row in M]
    assert len(set(x))==64
    width=len(degrees)+1
    R,S=[],[]
    for j in range(7):
        b=2**(6-j)
        R.append(rank(sum(v<<(i*width) for i,v in enumerate(x[a:a+b])) for a in range(0,64,b)))
        S.append(rank(sum(((x[a+i]>>k)&1)<<i for i in range(b))
                      for a in range(0,64,b) for k in range(width)))
    cuts[tuple(R[:3]+S[3:])]+=1
    return tuple(prod(R[:s])*prod(S[s:]) for s in range(8))

here=Path(__file__).parent
M=(here/'matrix.txt').read_text().splitlines()
sets=[tuple(map(int,row.split())) for row in (here/'solutions.txt').read_text().splitlines()]
records=[]
all_losses=[]
cuts=Counter()
for A in sets:
    intact=profile(A)
    losses=[profile(tuple(x for x in A if x!=d)) for d in A]
    all_losses.extend(losses)
    worst=tuple(map(max,zip(*losses)))
    assert all(x<=y for x,y in zip(worst,intact))
    records.append((intact,worst,A))
print('intact and worst deletion, counts')
for (a,b),count in sorted(Counter((a,b) for a,b,_ in records).items()):
    print(a,b,count)
for i in (0,1):
    for sites in (range(8),[7]):
        scores=[(min(r[i][s] for s in sites),r[-1]) for r in records]
        lo,A=min(scores)
        print(i, list(sites),lo,max(scores)[0],sum(v==lo for v,_ in scores),A,round(log2(lo),6))
print('pivots alone',profile([128-2**i-(7-i) for i in range(1,7)]))
print(Counter((min(x),x[3]) for x in all_losses))
print(cuts)
assert cuts=={(1,2,4,5,3,2,1):211}
assert len(all_losses)==189 and all(x[3]==min(x)==240 and x.count(240)==1 for x in all_losses)
assert all(x[3]==min(x)==240 and x.count(240)==1 for x,_,_ in records)
