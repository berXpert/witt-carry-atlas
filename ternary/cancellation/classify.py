"""Exact trigger and next digit for any finite ternary interior. Python 3."""
import sys
from series import series

def classify(w):
    if set(w)-set('012'):
        raise ValueError("Use only 0, 1, 2")
    k=4
    while True:
        a=series(w,k)
        d=next((i for i,c in enumerate(a) if c),None)
        if d and 2*d<=k: break
        k*=2
    z=series(w+'0',2*d)
    for j in range(1,2*d+1):
        if z[j]!=a[j]:
            return d, str(j), (z[j]-a[j])%3 if j==2*d else None
    return d, '>'+str(2*d), None

if __name__=='__main__':
    print("interior   d   e   cancelling digit")
    for w in sys.argv[1:] or ['','1','11','111','1111','11111','1101','11001','1201','12011','120110','1201102','12011021']:
        d,e,b=classify(w)
        print(w or '-',d,e,b or '-')
        if b:
            a=series(w+str(b),2*d)
            assert not any(a)
            assert series(w+str(3-b),2*d)[2*d]
            assert not classify(w+str(b))[2]
