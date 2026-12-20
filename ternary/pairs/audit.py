from atlas import *
import itertools
from pathlib import Path
a,P,U,Z,w=get(243)
valid={p for p in P if max(p)<=243}
assert len(valid)==903 and len({Fraction(e,d) for d,e in valid})==328
assert Counter((e>2*d)-(e<2*d)for d,e in valid)=={-1:252,0:38,1:613}
assert {e for d,e in P if e<2*d and e<=243 and e%6}==set()
assert {d for d,e in P if e in (27,81,243)}=={1}
assert set(range(1,244))-{e for d,e in P}=={1,2,3,5,7,9,11,13}
odd={d for d,e in P if 1<d<=243 and d%2}
assert len(odd)==31
hits=set()
for d,e,z,b,c in a:
    if e==2*d:
        hits.update(a[j][0] for j in (b,c)if e<a[j][0]<=243)
assert odd<=hits
assert {d for d,e in P if d<=243}-hits=={1,2,4,6,8,16}
assert {d for d,e in valid if 7*e==8*d}=={63,126,189}
for g in range(117):
    s='0'*g
    assert (1,4 if not g else 10 if g==1 else 2*g+11) in P
    i=0
    for c in s:i=a[i][2]
    assert a[i][:2]==(1,4 if not g else 10 if g==1 else 2*g+11)
for n in range(1,8):
    s='10'*(n-1)+'1';x=2**n
    i=0
    for c in s:i=a[i][2+int(c)]
    assert a[i][:2]==(x,min(244,2*x))
    for k in range(1,66):
        i=a[i][2]
        assert a[i][:2]==(x,min(244,(2*k+1)*x))
S={0}
for k in range(7):
    old=set()
    while old!=S:
        old=S.copy()
        S|={a[i][2]for i in S}
    assert max(a[i][0]for i in S)==[1,2,5,13,29,65,169][k]
    S={j for i in S for j in a[i][3:]}
print('Paired graph checks passed')
