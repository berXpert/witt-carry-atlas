"""Check the frozen C14.176 or C14.180 population and evaluate bounds exactly."""
from ast import literal_eval
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, gcd, prod
from argparse import ArgumentParser
from pathlib import Path

if not __debug__:
    raise RuntimeError("assertions required")

parser = ArgumentParser()
parser.add_argument('--cycle26', action='store_true')
fresh = parser.parse_args().cycle26
panel, residue = (26,11) if fresh else (25,5)
here = Path(__file__).resolve().parent.parent / f"family{panel}"
primes = [p for p in range(37,998) if all(p%i for i in range(2,p))]


def read(path):
    return [literal_eval(line) for line in path.read_text().splitlines()]


def population():
    # Reverse the GP scan. Solve the two root conditions for n given m.
    c = next(i for i in range(2783) if (4*i-1)%121==(5*i-1)%23==0)
    for X in (8000,16000,32000):
        box = []
        for m in range(13*X+1,14*X+1):
            if m%6:
                continue
            n0 = residue + 12*((c*m-residue)*pow(12,-1,2783)%2783)
            for n in range(X+1+(n0-X-1)%33396,2*X+1,33396):
                if gcd(m,n)!=1:
                    continue
                A = 27*m**8-18*m**4*n**4+24*m*m*n**6-n**8
                B = 243*m**8-648*m**6*n*n+54*m**4*n**4-n**8
                assert n%12==residue and (m-4*n)%121==(m-5*n)%23==0
                assert A%11==B%23==0 and gcd(A,B)==1
                if A%121 and B%529:
                    box.append((n,m,A,B))
        for n,m,A,B in sorted(box):
            yield X,m,n,A,B


def score(t):
    a,b,c,d,e,f = t
    good = (a*f-b*e+c*d)%3!=0
    zero = not any(t)
    lines = 4*(not good)+36*zero
    z = [(x==0)+(y==0) for x,y in [(a,f),(b,e),(c,d)]]
    h = z.count(0)
    U = h*(2-h)
    V = sum(Q(z[(i+1)%3]*z[(i+2)%3],4) for i in range(3) if z[i]==0)
    B = Q(sum(not any(s) for s in combinations(t,4)),15)
    # Independently compute both margins from the fifteen labeled projections.
    u = v = 0
    for S in combinations(range(6),4):
        active = sum(i in S and 5-i in S and bool(t[i]*t[5-i]) for i in range(3))
        u += Q(active,6)-2*(active==2)
        if sum(i in S and 5-i in S for i in range(3))==1:
            v += Q(active*(sum(bool(t[i]) for i in S)==2),4)
    assert (u,v)==(U,V) and max(U,V)<=int(h==1)<=good and B>=zero
    s = sum(map(bool,t))
    D = 40-16*s+4*comb(s,2)-12*h+8*h*(s-2)-4*comb(s,4)
    F = 4-4*(h==1)+36*zero
    assert lines <= F <= D <= 40
    assert D == F+20*(s==1)+8*(s==2 and h==0)
    return h,good,zero,U,V,B,D,lines


for vector in product(range(3),repeat=6):
    score(vector)

rows = read(here/'panel.txt')
expected = list(population())
assert len(expected)==len(rows)
for cycle in range(23,panel):
    old = read(here.parent/f'family{cycle}'/'panel.txt')
    assert not ({tuple(r[1:3]) for r in old} & {tuple(r[1:3]) for r in rows})
raw = read(here/'entries.txt')
entries = {tuple(r[1:4]):r[4:] for r in raw if r[0]==panel}
assert len(entries)==len(raw)
groups = defaultdict(list)
stages = defaultdict(Counter)
for row,(X,m,n,A,B) in zip(rows,expected):
    marks = [p for p in primes if A*B%p==0]
    assert row[:4]==[X,m,n,marks]
    S = stages[X]
    S['eligible']+=1
    t = len(marks)
    if not marks or t%2 or any(A*B%(p*p)==0 for p in marks):
        assert len(row)==4
        S['empty' if not t else 'odd' if t%2 else 'repeat']+=1
        continue
    assert row[4]%2==0 and 2<=row[4]<=t+2
    if row[4]!=t+2:
        assert len(row)==5
        S['singular']+=1
        continue
    S['scored']+=1
    a,b,k,d,z,P,e,R,f = row[5:]
    for F,mark,ps,es,num in [(A,11,P,e,a),(B,23,R,f,b)]:
        assert ps==sorted(set(ps)) and len(ps)==len(es) and min(es)>0
        assert F==mark*prod(p**j for p,j in zip(ps,es))
        assert len(set(ps)-set(marks))==num and num>0
        assert any(p not in marks and j%3 for p,j in zip(ps,es))
    assert k==a+b-2 and 0<=d<=k and (k-d)%2==0 and z==(3**d-1)//2+3*(k%2)
    if k!=4:
        continue
    S['order4']+=1
    mask,T = entries.pop((X,m,n))
    assert 0<=mask<16 and len(T)==6 and set(T)<={0,1,2}
    result = score(T)
    assert result[-1]==z
    for group in ('all',f'box/{X}',f'split/{a}/{b}',f'window/{t}',f'joint/{t}/{a}/{b}'):
        groups[group].append(result)
assert not entries
print("X,eligible,empty,odd,repeat_even,singular,scored,order4")
for X,S in stages.items():
    print(X,*(S[key] for key in ('eligible','empty','odd','repeat','singular','scored','order4')),sep=',')
print("group,N,h0,h1,h2,h3,success,zero,sumU,sumV,sumB,marginU,marginV,boundU,boundV,best,mean" + (",lines,sumD,marginD,boundD" if fresh else ""))
for group,G in sorted(groups.items()):
    N = len(G)
    hist = Counter(r[0] for r in G)
    good,zero,U,V,B,D,lines = map(sum,list(zip(*G))[1:])
    u,v = U-9*B,V-9*B
    bounds = [4-4*x/N for x in (u,v)]
    assert Q(lines,N)<=min(bounds) and lines==4*(N-good)+36*zero
    print(group,N,*(hist[i] for i in range(4)),good,zero,U,V,B,u,v,
          *bounds,min(bounds),Q(lines,N),*([lines,D,4*N-D,Q(D,N)] if fresh else []),sep=',')
