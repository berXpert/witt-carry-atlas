"""Run the minus-branch constant tests using only sparse pairs."""
from collections import Counter
from runpy import run_path

histories=run_path('../support/check.py')['histories']
def gate(Z,R,g,h,e):
    # Z, R are the row-17 trits, with global signs already normalized
    # so the row-18 baseline coefficient is 1 or 0.
    l=Z[0]
    P=[1]+[-l*x for x in Z[1:]]
    L=[(y-g*x)%3 for y,x in zip(R,P)]
    assert L[0]==int(e==-1)
    # X = l + a t^13122, Y = L[0] + v t^13122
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
    return 'D', [(-l*(J[i+1]+v[i]))%3 for i in range(2)]


def failures():
    for word,Z,R in histories(8):
        for g in (-1,1):
            t=(R[0]-g)%3
            if not t:
                continue
            key=gate([t*x%3 for x in Z],[t*x%3 for x in R],g*t,1,-1)
            if key[0]!='D' or key[1][0]!=2:
                continue
            assert g*t%3==1 and t*Z[0]%3==1 and R[0]*t%3==2
            assert int(word[-1])*t%3==1 and int(word[-2])*t%3==2
            lead=(-key[1][1]-t*R[1])%3
            assert lead
            yield word,t,lead

if __name__=='__main__':
    cases=list(failures())
    assert len(cases)==8
    for w,t,lead in cases:
        print(w+str(t)*2,"first multiplier",lead,"at 4374")
