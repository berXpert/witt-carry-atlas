"""Independent RR7 review. Integer ghosts on all 56 silent inputs."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from math import comb
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError('enable assertions')

ORIGIN = 6561
END = ORIGIN+546


def q(i):
    power = 1
    while i%(power*3)==0:
        power *= 3
    return power


def act(P,m,c):
    # Change parameter by t -> t(1+c t^m).
    if c==0:
        return P
    out = P.copy()
    for i,v in P.items():
        stride = m*q(i)
        for r in range(1,(END-i)//stride+1):
            j = i+r*stride
            out[j] = (out.get(j,0)+v*comb(i//q(i),r)*c**r)%3
    return {i:v for i,v in out.items() if v}


def normal(P,x):
    assert {i for i in P if i<6588}=={4374,6318,6534}
    assert all(P[i]==x for i in (4374,6318,6534))
    assert P[6714]==(-x)%3 and P[7064]
    assert all(i>=6714 or i%27==0 for i in P)
    assert all(i>=7064 or i%9==0 for i in P)
    candidates = set()
    for delta,a in product((1,2),range(3)):
        R = act({i:v*pow(delta,i,3)%3 for i,v in P.items()},1,a)
        for m in range(2,9):
            j = 6534+27*m
            R = act(R,m,x*R.get(j,0)%3)
            assert j not in R
        candidates.add(R.get(6786,0))
    assert len(candidates)==1
    return candidates.pop()


def decode(A,x,s):
    assert A[4374]==x
    if A.get(5832):
        return 32808,1
    if A.get(6480):
        return 32814,1
    assert all(i in {4374,6318,6534} for i in A if i<ORIGIN)
    assert [A[i] for i in (4374,6318,6534)]==[x]*3
    if A.get(ORIGIN):
        assert s==(-x if A.get(6570) else x)%3
        assert all(i==6561 or i==6570 for i in A if ORIGIN<=i<=6570)
        return 32805,s*A[ORIGIN]%3
    Y = normal(A,x)
    Z = A[7064]
    triples[x,s,Y,Z] += 1
    return (32856 if Y==x else 32832),-s*(Y+(1-Y*Y)*Z)%3


def decode_B(B):
    s = int(B[8748])
    if B[10908]=='0':
        return (32814 if B[10206]!='0' else 32808),1
    x = -int(B[10206])%3
    if B[10935]!='0':
        return 32805,-x*int(B[10935])%3
    v = int(B[10986])
    K = (int(B[10992])-s*v*int(B[10962]))%3
    return (32832,-x*s*v*K%3) if K else (32856,-x*s%3)


def read(row):
    a,b = check_output([sys.argv[1]],input=f'{row[0]} 10992 2\n',text=True).split()
    assert len(a)==len(b)==10993
    return a[:END+1],b


root = Path(__file__).resolve().parents[2]
rows = [r.split() for r in (root/'rr5/ghost/rows.txt').read_text().splitlines()
        if int(r.split()[4])>=32805]
assert len(rows)==56
triples = Counter()
classes = defaultdict(list)
with ThreadPoolExecutor(4) as pool:
    for row,(a,b) in zip(rows,pool.map(read,rows)):
        w,x,s,slots,h,c = row
        x,s,h,c = map(int,(x,s,h,c))
        A = {i:int(v) for i,v in enumerate(a) if int(v)}
        assert decode(A,x,s)==decode_B(b)==(h,c)
        if h>=32832:
            classes[a].append((w,s,h,c))
print('56 A and B comparisons')
print('x s Y Z count')
for key,v in sorted(triples.items()):
    print(*key,v)
print('deep raw A classes through +546',Counter(map(len,classes.values())))
assert Counter(map(len,classes.values()))=={1:16,2:8}
for pair in classes.values():
    if len(pair)==2:
        (w,s,h,c),(v,t,j,d)=pair
        assert h==j and s!=t and c!=d
        print('opposite',w,v,h,c,d)
