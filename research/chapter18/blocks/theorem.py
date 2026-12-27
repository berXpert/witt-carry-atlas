"""Standalone finite checks for the two-seed obstruction. No repository needed."""
from itertools import product
from short_ghost import ghost
from predict import flip, slots, row_back, advance, quiet
from insertion import exhaustive

S='112112121222'

def jets(prefix,sign):
    m=3**(len(prefix)//2)
    A,B=ghost(prefix,6*m-1)
    assert A[2*m]*sign%3==2 and B[4*m]*sign%3==1
    return [{k:sign*row[base+k]%3 for k in range(1-m,m)} for row,base in [(A,3*m),(B,5*m)]]

def orders(x,beta,t):
    z=beta
    hist=[]
    for a,b in zip(map(int,t[::2]),map(int,t[1::2])):
        z=(z-a)%3
        hist.append((a,b,z))
    if not z:return None
    U,V={0:3-x,1:z},{0:z,1:x}
    for a,b,z in hist[::-1]:U,V=row_back(U,V,a,b,z,x)
    return U,V

def pair_proof():
    one='122211211'
    two='211112122'
    seeds=open('seeds.txt').read().split()
    assert one+S in seeds and two+flip(S) in seeds
    X,Y=jets(one,1),jets(two,2)
    print('centered raw trits after orientation')
    at=(-27,-9,-3,-1,0,2,6,18,54)
    print('offsets',at)
    for J in (X,Y):
        for row in J: print([row[i] for i in at])
    assert all(a[i]==b[i] for a,b in zip(X,Y) for i in range(-80,1))
    assert all(row[0]==0 for row in X+Y)
    assert X[0][-3]==2 and X[1][-3]==X[0][-1]==X[1][-1]==0
    assert X[1][-9]==1
    # Enumerate every primitive row through T^3, with no assumption on later trits.
    # The common correction at 54 drops out. No higher power can enter.
    def linear(J,U,V,r):
        return sum(v*p[r//(3**i)] for row,p in zip((U,V),J)
                   for i,v in enumerate(row) if r%3**i==0)%3
    cnt=0
    for trits in product(range(3),repeat=8):
        U,V=trits[:4],trits[4:]
        if not (U[0] or V[0]):continue
        if any(linear(X,U,V,r) for r in (-3,-9)):continue
        assert U[0]==0 and U[1]==V[0]!=0
        assert (linear(Y,U,V,54)-linear(X,U,V,54))%3==V[0]
        cnt+=1
    print('admissible primitive truncations',cnt)
    assert cnt==486

def fixed_suffix():
    for x in (1,2):
        for i,j in product('12',repeat=2):
            t='1'+i+'211'+j+'121222'
            assert orders(x,2,t) is None
            U,V=orders(x,0,t)
            assert min(min(U),min(V))==2
            assert orders(x,1,t)==({5:1,6:3-x,7:1},{4:1,7:x})
    # Reverse transition when each step gains exactly one power of T.
    for x in (1,2):
        for u,v,a,b,z in product(range(3),repeat=5):
            if not a*b:continue
            U,V=row_back({1:u},{0:v,1:x},a,b,z,x)
            if v==( -(1+b*z)*u )%3:
                assert U.get(1,0)==0
                assert U.get(2,0)==(u+a)%3 and V.get(1,0)==(v+b*z*u)%3
                assert V[2]==x
            else:assert U.get(1,0)!=0
    print('suffix orders and reverse transitions passed')
    print('five-slot insertion identity',exhaustive())

def verify_seeds():
    from predict import project,short
    import predict,sys
    # Supply a Python integer-ghost oracle in process.
    def tiny(p):
        m=3**(len(p)//2)
        a,b=ghost(p,5*m+2*m//3-1)
        return a[3*m:3*m+2*m//3],b[5*m:]
    predict.short=tiny
    seeds=open('seeds.txt').read().split()
    assert len(seeds)==len(set(seeds))==28
    for w in seeds:
        assert quiet(*slots(w))
        n=3**(len(w)//2-6)
        L=project(w)[2]
        assert min(L)==51*n and L[51*n]==1
        t=w if w[-1]=='2' else flip(w)
        assert t.endswith(S)
        for i,j in product('12',repeat=2):
            y=t[:-12]+f'1{i}211{j}121222'
            if y!=t:
                if w[-1]=='1':y=flip(y)
                assert quiet(*slots(y))
                assert min(project(y)[2])==27*n
    print('28 starting records and 84 alternative suffixes passed')
if __name__=='__main__':
    if not __debug__:raise SystemExit('enable assertions')
    pair_proof()
    fixed_suffix()
    verify_seeds()
