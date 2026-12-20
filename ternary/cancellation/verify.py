"""Independent check of the five categories with the unscaled ghost formula."""
from itertools import product
from classify import classify

def category(w):
    d,e,b=classify(w)
    if e.startswith('>'): c=4
    elif int(e)*2<3*d: c=0
    elif int(e)*2==3*d: c=1
    elif int(e)<2*d: c=2
    else: c=3
    return c,b

count=0
for length in range(1,7):
    for digits in product('012',repeat=length):
        if digits[-1]=='0': continue
        w=''.join(digits)
        c,b=category(w)
        for t in '12':
            u,_=category(w+t)
            assert u==[4,3,2,0 if b==int(t) else 1,1][c], (w,c,b,t,u)
            count+=1
print(count,'nonzero extensions checked')
