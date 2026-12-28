"""Rebuild eligibility by numerator and report all measured tails."""
from ast import literal_eval
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd, prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("assertions required")
here = Path(__file__).resolve().parent
windows = [p for p in range(37,998) if all(p%i for i in range(2,p))]
rows = iter(map(literal_eval,(here/'panel.txt').read_text().splitlines()))
groups = defaultdict(list)
stages = defaultdict(Counter)
# n = 1 mod 12, n = m/4 mod 121, n = m/5 mod 23
c = next(i for i in range(2783) if (4*i-1)%121==0 and (5*i-1)%23==0)
for X in (8000,16000,32000):
    box = []
    for m in range(13*X+1,14*X+1):
        if m%6:
            continue
        start = 1+12*((c*m-1)*pow(12,-1,2783)%2783)
        for n in range(X+1+(start-X-1)%33396,2*X+1,33396):
            if gcd(m,n)!=1:
                continue
            A = 27*m**8-18*m**4*n**4+24*m**2*n**6-n**8
            B = 243*m**8-648*m**6*n**2+54*m**4*n**4-n**8
            assert (m-4*n)%121==(m-5*n)%23==0 and n%12==1
            assert gcd(A,B)==1 and A%11==B%23==0
            if A%121 and B%529:
                box.append((n,m,A,B))
    for n,m,A,B in sorted(box):
        row = next(rows)
        v = [p for p in windows if (A*B)%p==0]
        assert row[:4]==[X,m,n,v]
        t = len(v)
        stage = stages[X]
        stage['eligible'] += 1
        if not t or t%2 or any(A*B%(p*p)==0 for p in v):
            assert len(row)==4
            stage['empty' if not t else 'odd' if t%2 else 'repeat'] += 1
            continue
        assert row[4]%2==0 and 2<=row[4]<=t+2
        if row[4]!=t+2:
            assert len(row)==5
            stage['singular'] += 1
            continue
        stage['scored'] += 1
        a,b,k,d,z,P,e,Q,f = row[5:]
        for F,mark,ps,es,num in [(A,11,P,e,a),(B,23,Q,f,b)]:
            assert ps==sorted(set(ps)) and len(ps)==len(es) and min(es)>0
            assert F==mark*prod(p**j for p,j in zip(ps,es))
            assert len(set(ps)-set(v))==num and num>0
            assert any(p not in v and j%3 for p,j in zip(ps,es))
        assert k==a+b-2 and 0<=d<=k and (k-d)%2==0
        lines=(3**d-1)//2
        assert z==lines+3*(k%2) and z>=4*(d>0)
        names=['all',f'box/{X}',f'marks/{t}',f'order/{k}',f'nullity/{d}',
               f'split/{a}/{b}',f'panel/{X}/{t}/{a}/{b}/{d}']
        if t>=4:
            names.append('four_or_more')
        if sum(e+f)-t<=12:
            names.append('at_most_twelve')
        if max(e+f)>1:
            names.append('repeats')
        if d>=3:
            names.append('high_nullity')
        for name in names:
            groups[name].append((k,d,lines,z))
assert next(rows,None) is None
print("X,eligible,empty,odd_window,repeat_even,singular,scored")
for X,S in stages.items():
    assert sum(S.values())==2*S['eligible']
    print(X,*(S[i] for i in ('eligible','empty','odd','repeat','singular','scored')),sep=',')
print("group,N,odd,success,lines,even_lines,Z,mean_Z,even_mean,excess_over_four_per_failure")
for name,G in sorted(groups.items()):
    N=len(G)
    odd=sum(k%2 for k,d,l,z in G)
    success=sum(d==0 for k,d,l,z in G)
    lines=sum(l for k,d,l,z in G)
    even=sum(l for k,d,l,z in G if k%2==0)
    cost=sum(z for k,d,l,z in G)
    assert cost==lines+3*odd and 4*(N-success)<=cost
    print(name,N,odd,success,lines,even,cost,Fraction(cost,N),
          Fraction(even,N-odd) if N>odd else '-',cost-4*(N-success),sep=',')
