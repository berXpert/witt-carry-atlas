"""Freeze the Cycle 4 candidate rule before the twenty-digit census."""
from pathlib import Path
import sys
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'suffix4'))
from check import add, beta, candidates, formal, multiply, power, seeds, sum_terms

d=1944
K=83*d//2
routes=[{(x,y):sum_terms(167,(1,formal(b,x,2)),(-1,formal(b,y,2)))
         for x,y in candidates(b)} for b in range(3)]
print('routes',list(map(len,routes)))
records=[]
for w,A,B in seeds(Path(sys.argv[1]),14):
    b=beta(w)
    a={k-d:v for k,v in A.items() if k<=2*d}
    Z=add(11*d//4+1,(1,B),(-b,multiply(A,A,11*d//4+1)))
    z={k-9*d//4:v for k,v in Z.items()}
    assert min(a)==min(z)==0
    cache={}
    for (x,y),poly in routes[b].items():
        parts=[]
        for (i,j),v in poly.items():
            start=(4*i+9*j)*d//4
            cap=K-start+1
            if cap<=0: continue
            assert cap<=d+1
            assert j%3==0 or cap<=d//2+1
            if (i,j) not in cache:
                term=multiply(power(a,i,cap),power(z,j,cap),cap)
                cache[i,j]={start+k:t for k,t in term.items()}
            parts.append((v,cache[i,j]))
        diff=add(K+1,*parts)
        records.append((sorted(diff)[:4],w+x,w+y))
assert len(records)>32000
print('tested',len(records))
M=max(t[0] if t else K+1 for t,x,y in records)
print('first',M,'fourth',max(t[3] if len(t)==4 else K+1 for t,x,y in records))
kept=[(x,y,t) for t,x,y in records if sum(k<=M for k in t)<=3]
print('retained',len(kept),'endpoints',len({w for x,y,t in kept for w in (x,y)}))
print('supports',Counter(tuple(k for k in t if k<=M) for x,y,t in kept))
for x,y,t in sorted(kept):
    print(x,y,*t)
