"""Rank and naturality checks for the depth-486 lifting problem."""
from collections import Counter
from pathlib import Path
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")


def rank(columns):
    pivots={}
    for v in columns:
        while any(v):
            i=next(i for i,x in enumerate(v) if x)
            if i not in pivots:
                pivots[i]=[x*v[i]%3 for x in v]
                break
            v=[(a-v[i]*b)%3 for a,b in zip(v,pivots[i])]
    return len(pivots)


def change(v,base,c):
    # t -> t+c t^2
    return [sum(v[j]*comb(base+j,i-j)*c**(i-j) for j in range(i+1))%3
            for i in range(len(v))]


def cube(a):
    v=[0]*30
    v[::3]=a
    return v


def basis(n):
    for j in range(n):
        yield [int(i==j) for i in range(n)]


for c in (1,2):
    for a in basis(10):
        assert change(cube(a),1215,c)==cube(change(a,405,c))
    for h in basis(30):
        # g is just u t^486 to this relative precision, and u is a unit.
        assert change(h,1215,c)==change(h,729,c)
print("cutoff H0 H1 Euler")
for m in range(729,760):
    columns=[cube(a) for a in basis(10)]
    columns.extend([0]*(m-729)+h for h in basis(759-m))
    r=rank(columns)
    kernel,coker=len(columns)-r,30-r
    assert kernel==sum(3*i>=m-729 for i in range(10))
    assert kernel-coker==739-m
    print(m,kernel,coker,kernel-coker)

# Detect exactly when the discrepancy ceases to be in the Frobenius image.
rows=Counter()
data=Path(__file__).resolve().parents[1]/"orbits/census.txt"
for line in data.read_text().splitlines():
    w,s,*rest=line.split()
    e=rest[7]
    assert len(e)>=116
    j=next((i for i,x in enumerate(e,1134) if i%3 and x!="0"),1296)
    aligned=int(w[-1])==int(s)
    assert (j<1250)==aligned
    rows[aligned,j<1245]+=1
print("unit rows (digit equals trigger, class visible at N=1245)",sorted(rows.items()))
