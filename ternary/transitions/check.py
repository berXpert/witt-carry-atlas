"""Check the formulas with the unscaled integral ghost recurrence. Python 3."""
from functools import lru_cache
from fractions import Fraction
from series import series
import sys

@lru_cache(maxsize=1000)
def pair(w):
    K=16
    while True:
        a=series(w,K)
        z=series(w+'0',K)
        d=next((j for j,x in enumerate(a) if x),None)
        e=next((j for j,x in enumerate(a) if x!=z[j]),None)
        if d and e:return d,e
        K*=2

def predict(w,g):
    d,e=pair(w)
    if g<1 or not w or w[-1]=='0' or not 3*d<2*e<4*d:
        raise ValueError('Use a positive gap after a trapped word ending in 1 or 2.')
    return (3*e if g==1 else 5*d),6*d

def verify(w,limit):
    d,e=pair(w)
    print(w,(d,e),Fraction(e,d),flush=True)
    for b in '12':
        assert pair(w+b)==(e,3*d)
        for c in '12':
            assert pair(w+b+c)==(3*d,3*e)
    assert pair(w+'0')==(d,3*d)
    for g in range(1,limit+1):
        v=w+'0'*g
        target=predict(w,g)
        for b in '12':
            assert pair(v+b)==(2*d,4*d)
            assert pair(v+b+b)==target
            assert pair(v+b+str(3-int(b)))==(4*d,6*d)
        print(' gap',g,'both repeated choices',target,flush=True)

if __name__=='__main__':
    if len(sys.argv)>1:
        verify(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 2)
    else:
        for w,limit in [('1101',5),('11011',3),('11021',3),('1212011',3)]:
            verify(w,limit)
        assert pair('11')==(5,6)
        assert pair('11001')==(10,20)
        assert pair('110101101')==(108,180)
        assert pair('1101001101')==(100,180)
        print('All checks passed.')
