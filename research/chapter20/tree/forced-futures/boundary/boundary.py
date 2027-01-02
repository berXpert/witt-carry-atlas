"""Exact arithmetic checks for the 5/3 boundary under Chapter 20's carry lemmas."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path

HERE = Path(__file__).parent

def floor(word, orders):
    # Input and scalar Witt-difference floors from testall.py and verify11.py.
    def low(j):
        if j < 17:
            return [2,3,9,21][j] if j < 4 else [21,27,81][j%3] * 9**(j//3-1)
        return 3**((2*j-3)//3+1)
    def close(v):
        for i in range(1,len(v)):
            v[i] = min(v[i],3*v[i-1])
        return v
    A = [low(i) for i in range(60)]
    A[0] = 1
    A[2] = 3
    A = close(A)
    def step(A,c,d):
        def bound(j):
            return low(j) if c != '0' else ([1,3,3][j] if j<3 else 10**50)
        B = close([min(v,A[0]*bound(i)) for i,v in enumerate(A[1:])])
        B[0] = d
        return B
    # Leading zeros preserve the lower bound.
    assert all(x>=y for x,y in zip(step(A,'0',1),A))
    for c,d in zip(word,orders):
        A = step(A,c,d)
    return [F(x,orders[-1]) for x in A]

def gap(w):
    a,_,_,c,d = w
    return F(0) if a!=c else F(1,3) if c==d else F(1,9)

def check(w):
    a=F(5,3)
    ds=[2,5,5,10,18]
    b=4+gap(w)
    R=[3**(i//2)*(a if i%2 else 1) for i in range(10)]
    W=floor(w,ds)
    D=[0,0,F(9,2)]
    for j in range(3,10):
        D.append(max(R[j],min([3**(j-i)*W[i] for i in range(2,j+1)] +
                  [D[i]+(3**(j-i)-1)*R[i] for i in range(2,j)])))
    assert min(D[6],3*D[4],9*D[2],27*a)>27+b
    assert min(D[8],3*D[6],9*D[4],27*D[2],81*a)>88
    for step in range(3):
        e=[0]
        for j in range(1,len(R)-1):
            e.append(min([3**j+R[1]-1]+[e[i]+(3**(j-i)-1)*
                         min(R[i+1],e[i]) for i in range(1,j)]))
        assert e[7-step]>88
        if step==2:
            assert R[1:]==[1+b,9,15,27,45,81,135]
            assert R[2]>3+b and R[3]>=9+b
            assert D[6]>88 and min(D[7],e[6])>243+6*b
            break
        assert e[5-step]>27+b
        for i in range(1,len(e)):
            if e[i]<R[i+1]:
                assert e[i]==3**i+R[1]-1 and all(
                    e[i]<e[j]+(3**(i-j)-1)*min(R[j+1],e[j]) for j in range(1,i))
        ties = [i for i in range(1,len(e)) if e[i]==R[i+1]]
        assert ties==([1] if step==1 else [])
        D=[0,0]+[min(D[i+1],e[i],3*e[i-2] if i>=3 else 3) for i in range(2,len(e))]
        R=[1]+[min(e[i],R[i+1]) for i in range(1,len(e))]
        if step==1:
            assert R[1]==5
            R[1]+=gap(w)  # supplied by the local coefficient argument
    z=243+6*b
    R=[1,3+b,9+b,27,45,81,135]
    C=135-6*b
    assert R[6]+243-z==C and b+2< F(81,10)
    W=floor(w+'000',ds+[18]*3)
    D=R[:6]+[z]
    for j in range(7,43):
        R.append(3*R[j-2])
        D.append(D[-1]+2*R[j-1])
        assert min([W[i]*3**(j-i) for i in range(2,j+1)]+
                   [D[i]+(3**(j-i)-1)*min(R[i],3*R[i-2]) for i in range(2,j-1)])>D[j]
    return C

stems=[a+a+'0'+c+d for a,c,d in product('12',repeat=3)]
words=sorted('0'*k+w+'0'*m for w in stems for k in range(3) for m in (2,3))
assert (HERE/'words.txt').read_text().split()==words
rows={w:list(map(int,v)) for w,*v in map(str.split,(HERE/'direct.txt').read_text().splitlines())}
assert sorted(rows)==words
for w in stems:
    C=check(w)
    for k in range(3):
        u='0'*k+w
        assert rows[u+'00'][:8]==[18,18*(5+gap(w)),162,270,486,810,1458,2430]
        r=rows[u+'000']
        assert r[:8]==[18,18*(7+gap(w)),18*(13+gap(w)),486,810,1458,2430,4374]
        assert max(r[11:13])>18*(87+gap(w))
        assert r[19]==18*(267+6*gap(w))
        assert F(r[6]+r[7]-r[19],18)==C
    print(w,gap(w),C)
print('48 direct rows and 8 conditional tail comparisons passed')
