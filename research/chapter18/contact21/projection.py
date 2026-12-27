"""Check the change of origin, primitive-row constraints and sparse counterexamples."""
from itertools import product
import sys
sys.path.insert(0,'../blocks')
from predict import slots, quiet, row_back, words
from short_ghost import ghost

if not __debug__:
    raise RuntimeError('enable assertions')
for x,beta,a,b in product((1,2),range(3),(1,2),(1,2)):
    z=(beta-a)%3
    c,e=a*x,b*z
    assert (c*(1+e)*x-e*beta-(a-b*z*z))%3==0
    assert (c*x-beta+z)%3==0
    if z:
        assert (-x*x-z*z)%3==1 and (z*x-x*z)%3==0
    # A pair that gains one T with zero first constant before it.
    for u,v in product(range(3),repeat=2):
        if not v or ((1+e)*u+v)%3:continue
        assert e%3!=2 and (e*u+v)%3!=0
        if e%3==1:assert u==v
    if e%3==2:
        for u,v in product((1,2),range(3)):
            U,V=row_back({0:u},{0:v},a,b,z,x)
            if U.get(1,0)==V[0]:
                assert u==c*v%3
print('shift and row identities passed')

jets=[]
for seed,sign in [('122211211',1),('211112122',2)]:
    A,B=ghost(seed,459)
    jets.append([{i:sign*r[i+j]%3 for i in range(-81,55)}
                 for r,j in ((A,243),(B,405))])
    p,q=jets[-1]
    q[-81]=(-q[-81])%3
    assert p[0]==q[0]==0
    print(seed,[(i,p[i],q[i]) for i in (-81,-27,-9,-3,-1,2,6,18,54)])

def read(U,V,jet,n):
    return sum(c*row[n//3**i] for r,row in zip((U,V),jet)
               for i,c in enumerate(r) if n%3**i==0)%3

count=0
for trits in product(range(3),repeat=8):
    U,V=trits[:4],trits[4:]
    if not (U[0] or V[0]):continue
    if any(read(U,V,jets[0],n) for n in (-3,-9,-27,-81)):continue
    assert U[0]==0 and U[1]==V[0]!=0 and (U[2]+V[2]-U[3])%3==0
    assert [read(U,V,j,54) for j in jets]==[2*V[0]%3,0]
    count+=1
assert count
print('primitive truncations',count)

S='112112121222'
for k in range(1,6):
    counter=[]
    for w in words(2*k):
        if not quiet(*slots('122211211'+w+S)):continue
        i=next((i for i in range(k) if w[2*i:2*i+2]!=('22','11')[i%2]),k)
        if i<k and w[2*i]==('1','2')[i%2]:counter.append(w)
    assert bool(counter)==(k==5)
    print(k,counter)
