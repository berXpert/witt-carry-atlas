"""Check the full panel population from scratch and aggregate exact costs."""
from ast import literal_eval
from collections import Counter
from csv import reader
from fractions import Fraction as Q
from math import gcd, prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("assertions required")
here = Path(__file__).resolve().parent
labels = {}
for line in reader((here.parent / 'comparison19/roots.csv').open()):
    _, p, q, r, s, rank = map(int,line[:6])
    assert labels.setdefault((p,q,r,s),rank) == rank
assert len(labels) == 196
primes = [p for p in range(47,168) if all(p%i for i in range(2,p))]
rows = iter(map(literal_eval,(here/'panel.txt').read_text().splitlines()))
cases = []
print("X,eligible,two_simple,scored,odd,invertible,sum_Z")
for X in (1000,2000,4000):
    eligible = two = 0
    box = []
    for m in range(13*X+1,14*X+1):
        if m%6:
            continue
        for n in range(X+1,2*X+1):
            if (m-4*n)%11 or (m-5*n)%23 or gcd(m,n)!=1:
                continue
            A = 27*m**8-18*m**4*n**4+24*m*m*n**6-n**8
            B = 243*m**8-648*m**6*n*n+54*m**4*n**4-n**8
            if A%121 and B%529:
                box.append((n,m,A,B))
    for n,m,A,B in sorted(box):
        row = next(rows)
        eligible += 1
        v = [p for p in primes if A*B%p==0]
        assert row[:4] == [X,m,n,v]
        if len(v)!=2 or any(A*B%(p*p)==0 for p in v):
            assert len(row)==4
            continue
        two += 1
        def label(p):
            x = m*pow(n,-1,p)%p
            return x if B%p==0 else pow(3*x,-1,p)
        assert row[4] == labels[(*v,*map(label,v))]
        if row[4]==2:
            assert len(row)==5
            continue
        a,b,k,d,z,P,e,Qp,f = row[5:]
        for value,mark,ps,es,count in [(A,11,P,e,a),(B,23,Qp,f,b)]:
            assert ps==sorted(set(ps)) and len(ps)==len(es) and min(es)>=1
            assert value==mark*prod(p**j for p,j in zip(ps,es))
            assert len(set(ps)-set(v))==count and count>0
        assert k==a+b-2 and 0<=d<=k and (k-d)%2==0
        assert z==(3**d-1)//2+3*(k%2) and z>=4*(d>0)
        cases.append((X,a,b,k,d,z,max(e+f)))
    batch = [c for c in cases if c[0]==X]
    print(X,eligible,two,len(batch),sum(c[3]%2 for c in batch),
          sum(c[4]==0 for c in batch),sum(c[5] for c in batch),sep=',')
assert next(rows,None) is None
print("mean Z",Q(sum(c[5] for c in cases),len(cases)))
print("repeats",sum(c[6]>1 for c in cases),"above ten",sum(c[3]>10 for c in cases))
print("X,A_tail,B_tail,order,nullity,Z,count")
for key,count in sorted(Counter(c[:6] for c in cases).items()):
    print(*key,count,sep=',')

tau = Q(99,100)
assert Q(1998,1000)*tau*Q(81,10)>16
assert Q(1998,1000)*tau/12>Q(16,100)
assert 2*tau*Q(19,20)==Q(1881,1000)
assert tau*Q(1001,1000)<Q(996,1000) and (1+tau)/2+tau/1000<Q(996,1000)
