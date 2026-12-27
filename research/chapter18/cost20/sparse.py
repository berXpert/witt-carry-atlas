"""Run the minus-branch constant tests using only sparse pairs."""
from collections import Counter
from runpy import run_path

histories=run_path('../support/check.py')['histories']
def gate(Z,R,g,h,e):
    # Z, R are the row-13 trits, with global signs already normalized
    # so the row-14 baseline coefficient is 1 or 0.
    l=Z[0]
    P=[1]+[-l*x for x in Z[1:]]
    L=[(y-g*x)%3 for y,x in zip(R,P)]
    assert L[0]==int(e==-1)
    # X = l + a t^1458, Y = L[0] + v t^1458
    a=[Z[1]+g-h*L[0]**2]
    v=[L[1]]
    for i in range(1,len(Z)):
        a.append((Z[i+1] if i+1<len(Z) else 0)+g*l*Z[i]+h*L[0]*L[i])
        v.append(L[i+1] if i+1<len(L) else 0)
    def shift(a,v,l,e):
        d=[a[0]-int(e==1)]
        b=[v[0]+e*l*a[0]]
        for i in range(1,len(a)):
            d.append(a[i]+v[i-1]-e*l*a[i-1])
            b.append(v[i]+e*l*a[i])
        return d,b
    d,b=shift(a,v,l,e)
    d1,_=shift(d,b,l,1)
    d1[0]+=1
    z=[b0+l*(d0+d10) for b0,d0,d10 in zip(b,d,d1)]
    if (z[0]-l)%3 or (z[1]-d1[0]+1)%3:return 'constant'
    T=[l*(z[i+2]-d1[i+1]-l*z[i+1])-d1[i] for i in range(len(z)-2)]
    if (T[0]+1)%3:return 'T'
    if e==1:return 'delayed',next((729-729//3**i for i,x in enumerate(L) if x),729)
    if h==-1:return 'opposite'
    J=[-l*(T[i+1]+b[i]) for i in range(len(T)-1)]
    if (J[0]-1)%3:return 'J'
    return 'D',(-l*(J[1]+v[0]))%3

for j in (6,7,8):
    counts=Counter()
    example=None
    for word,Z,R in histories(j):
        for g in (-1,1):
            for h in (-1,1):
                t=(R[0]-g)%3
                s=t or 1
                key=gate([s*x%3 for x in Z[:6]],[s*x%3 for x in R[:6]],g*s,h,-1 if t else 1)
                counts[key]+=1
                if key==('D',2) and example is None:
                    example=word+str(g%3)+str(s*h%3)
    print(j,counts,example)
